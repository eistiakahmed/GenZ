#!/usr/bin/env python3
"""Persistent cross-session memory store for GenZ.

Stores architectural decisions, bug root-causes, and repository patterns
in a versioned JSON file paired with a SQLite FTS5 index for fast ranked search.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
import tempfile
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows fallback
    fcntl = None  # type: ignore[assignment]

try:
    import msvcrt
except ImportError:
    msvcrt = None  # type: ignore[assignment]

VALID_KINDS = ("decision", "bugfix", "pattern", "architecture")
SCHEMA_VERSION = 1
MAX_TITLE_LEN = 120


def resolve_store_path(scope: str, cwd: Path | None = None) -> Path:
    """Return the memory.json path for 'project' or 'global' scope."""
    if scope == "global":
        new_path = Path.home() / ".genz" / "memory.json"
        legacy = Path.home() / ".coding-brain" / "memory.json"
        return legacy if (not new_path.exists() and legacy.exists()) else new_path
    if scope == "project":
        base = cwd if cwd is not None else Path.cwd()
        new_path = base / ".genz" / "memory.json"
        legacy = base / ".coding-brain" / "memory.json"
        return legacy if (not new_path.exists() and legacy.exists()) else new_path
    raise ValueError(f"Invalid scope '{scope}': expected 'project' or 'global'")


def load_store(path: Path) -> dict[str, Any]:
    """Load and validate the memory store; returns empty structure if missing."""
    if not path.exists():
        return {"version": SCHEMA_VERSION, "entries": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Corrupted memory store at {path}: {exc}") from exc

    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise ValueError(f"Invalid memory store schema at {path}")
    return data


def save_store_atomic(path: Path, data: dict[str, Any]) -> None:
    """Atomically write store JSON via temp file + os.replace()."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=".memory-", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def _split_csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


@contextmanager
def _store_lock(path: Path) -> Iterator[None]:
    """Acquire an exclusive advisory lock for read-modify-write cycles."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_suffix(".lock")
    with open(lock_path, "a+", encoding="utf-8") as lock_file:
        if fcntl is not None:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
            try:
                yield
            finally:
                fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
        elif msvcrt is not None:  # pragma: no cover - Windows fallback
            msvcrt.locking(lock_file.fileno(), msvcrt.LK_LOCK, 1)
            try:
                yield
            finally:
                msvcrt.locking(lock_file.fileno(), msvcrt.LK_UNLCK, 1)
        else:  # pragma: no cover
            yield


def _fts_db_path(json_path: Path) -> Path:
    return json_path.with_suffix(".db")


def _sync_fts_index(json_path: Path, entries: list[dict[str, Any]]) -> bool:
    """Rebuild SQLite FTS5 index from entries. Returns False if FTS5 is unavailable."""
    db_path = _fts_db_path(json_path)
    try:
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                "CREATE VIRTUAL TABLE IF NOT EXISTS entries_fts USING fts5("
                "id UNINDEXED, kind, title, summary, tags, files, created_at UNINDEXED, raw_json UNINDEXED)"
            )
            conn.execute("DELETE FROM entries_fts")
            conn.executemany(
                "INSERT INTO entries_fts(id, kind, title, summary, tags, files, created_at, raw_json) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    (
                        str(e.get("id", "")),
                        str(e.get("kind", "")),
                        str(e.get("title", "")),
                        str(e.get("summary", "")),
                        " ".join(e.get("tags", [])),
                        " ".join(e.get("files", [])),
                        str(e.get("created_at", "")),
                        json.dumps(e, ensure_ascii=False),
                    )
                    for e in entries
                ],
            )
            conn.commit()
        return True
    except sqlite3.OperationalError:
        return False


def _query_fts(json_path: Path, needle: str, kind: str | None, limit: int) -> list[dict[str, Any]] | None:
    """Run BM25-ranked FTS5 query. Returns None if FTS5 is unavailable."""
    db_path = _fts_db_path(json_path)
    tokens = re.findall(r"[A-Za-z0-9_]+", needle)
    if not tokens:
        return None
    fts_expr = " AND ".join(f'"{t}"*' for t in tokens)
    try:
        with sqlite3.connect(db_path) as conn:
            sql = "SELECT raw_json FROM entries_fts WHERE entries_fts MATCH ?"
            params: list[Any] = [fts_expr]
            if kind is not None:
                sql += " AND kind = ?"
                params.append(kind)
            sql += " ORDER BY bm25(entries_fts) LIMIT ?"
            params.append(limit)
            rows = conn.execute(sql, params).fetchall()
            return [json.loads(r[0]) for r in rows]
    except sqlite3.OperationalError:
        return None


def add_entry(
    path: Path,
    *,
    kind: str,
    title: str,
    summary: str,
    tags: list[str] | None = None,
    files: list[str] | None = None,
) -> dict[str, Any]:
    """Validate and append a memory entry, returning the created record."""
    if kind not in VALID_KINDS:
        raise ValueError(f"Invalid kind '{kind}': must be one of {', '.join(VALID_KINDS)}")
    clean_title = title.strip()
    clean_summary = summary.strip()
    if not clean_title:
        raise ValueError("title must be non-empty")
    if len(clean_title) > MAX_TITLE_LEN:
        raise ValueError(f"title exceeds {MAX_TITLE_LEN} characters")
    if not clean_summary:
        raise ValueError("summary must be non-empty")

    entry = {
        "id": uuid.uuid4().hex[:12],
        "kind": kind,
        "title": clean_title,
        "summary": clean_summary,
        "tags": sorted(set(t.strip() for t in (tags or []) if t.strip())),
        "files": sorted(set(f.strip() for f in (files or []) if f.strip())),
        "created_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    with _store_lock(path):
        store = load_store(path)
        store["entries"].append(entry)
        save_store_atomic(path, store)
        _sync_fts_index(path, store["entries"])
    return entry


def query_entries(
    path: Path,
    *,
    q: str = "",
    kind: str | None = None,
    limit: int = 10,
) -> list[dict[str, Any]]:
    """Filter entries by optional kind and query (SQLite FTS5 when available), newest/best first."""
    if limit <= 0:
        raise ValueError("limit must be positive")
    if kind is not None and kind not in VALID_KINDS:
        raise ValueError(f"Invalid kind '{kind}': must be one of {', '.join(VALID_KINDS)}")

    entries = load_store(path)["entries"]
    needle = q.strip()

    if needle and entries:
        db_path = _fts_db_path(path)
        if not db_path.exists() or db_path.stat().st_mtime < path.stat().st_mtime:
            _sync_fts_index(path, entries)
        fts_hits = _query_fts(path, needle, kind, limit)
        if fts_hits:
            return fts_hits

    needle_lower = needle.lower()
    matches: list[dict[str, Any]] = []
    for entry in reversed(entries):
        if kind is not None and entry.get("kind") != kind:
            continue
        if needle_lower:
            haystack = " ".join(
                [
                    str(entry.get("title", "")),
                    str(entry.get("summary", "")),
                    " ".join(entry.get("tags", [])),
                    " ".join(entry.get("files", [])),
                ]
            ).lower()
            if needle_lower not in haystack:
                continue
        matches.append(entry)
        if len(matches) >= limit:
            break
    return matches


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="GenZ persistent memory store")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a memory entry")
    p_add.add_argument("--kind", required=True, choices=VALID_KINDS)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--summary", required=True)
    p_add.add_argument("--tags", default="")
    p_add.add_argument("--files", default="")
    p_add.add_argument("--scope", default="project", choices=("project", "global"))

    p_query = sub.add_parser("query", help="Query memory entries")
    p_query.add_argument("--q", default="")
    p_query.add_argument("--kind", default=None, choices=VALID_KINDS)
    p_query.add_argument("--limit", type=int, default=10)
    p_query.add_argument("--scope", default="project", choices=("project", "global"))

    p_list = sub.add_parser("list", help="List memory entries")
    p_list.add_argument("--limit", type=int, default=50)
    p_list.add_argument("--scope", default="project", choices=("project", "global"))

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        path = resolve_store_path(args.scope)
        if args.command == "add":
            entry = add_entry(
                path,
                kind=args.kind,
                title=args.title,
                summary=args.summary,
                tags=_split_csv(args.tags),
                files=_split_csv(args.files),
            )
            print(json.dumps(entry, indent=2))
        elif args.command == "query":
            results = query_entries(path, q=args.q, kind=args.kind, limit=args.limit)
            print(json.dumps(results, indent=2))
        elif args.command == "list":
            results = query_entries(path, limit=args.limit)
            print(json.dumps(results, indent=2))
        return 0
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
