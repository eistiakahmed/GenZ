"""Unit tests for scripts/memory_store.py."""

from __future__ import annotations

import sys
import tempfile
import threading
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import memory_store  # noqa: E402


class TestMemoryStore(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.store_path = Path(self.tmp.name) / ".genz" / "memory.json"

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_add_and_query_roundtrip(self) -> None:
        created = memory_store.add_entry(
            self.store_path,
            kind="decision",
            title="Use atomic writes",
            summary="Temp file + os.replace avoids partial JSON writes.",
            tags=["storage", "reliability"],
            files=["scripts/memory_store.py"],
        )
        self.assertEqual(created["kind"], "decision")
        self.assertEqual(created["tags"], ["reliability", "storage"])

        results = memory_store.query_entries(self.store_path, q="atomic")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["id"], created["id"])

    def test_query_filters_by_kind_and_limit(self) -> None:
        memory_store.add_entry(
            self.store_path, kind="bugfix", title="Fix A", summary="First bug"
        )
        memory_store.add_entry(
            self.store_path, kind="pattern", title="Pattern B", summary="Use helper"
        )
        memory_store.add_entry(
            self.store_path, kind="bugfix", title="Fix C", summary="Second bug"
        )

        bugfixes = memory_store.query_entries(self.store_path, kind="bugfix", limit=1)
        self.assertEqual(len(bugfixes), 1)
        self.assertEqual(bugfixes[0]["title"], "Fix C")

    def test_validation_rejects_bad_inputs(self) -> None:
        with self.assertRaises(ValueError):
            memory_store.add_entry(
                self.store_path, kind="invalid", title="T", summary="S"
            )
        with self.assertRaises(ValueError):
            memory_store.add_entry(
                self.store_path, kind="decision", title="   ", summary="S"
            )
        with self.assertRaises(ValueError):
            memory_store.query_entries(self.store_path, limit=0)

    def test_corrupted_json_raises_value_error(self) -> None:
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        self.store_path.write_text("{not-json", encoding="utf-8")
        with self.assertRaises(ValueError):
            memory_store.load_store(self.store_path)

    def test_concurrent_adds_do_not_lose_entries(self) -> None:
        errors: list[Exception] = []

        def worker(idx: int) -> None:
            try:
                memory_store.add_entry(
                    self.store_path,
                    kind="pattern",
                    title=f"Concurrent entry {idx}",
                    summary="Verify lock prevents lost updates.",
                )
            except Exception as exc:  # pragma: no cover
                errors.append(exc)

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(10)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(errors, [])
        entries = memory_store.query_entries(self.store_path, limit=20)
        self.assertEqual(len(entries), 10)

    def test_windows_msvcrt_lock_fallback(self) -> None:
        calls: list[int] = []

        class FakeMsvcrt:
            LK_LOCK = 1
            LK_UNLCK = 2

            @staticmethod
            def locking(_fd: int, mode: int, _nbytes: int) -> None:
                calls.append(mode)

        orig_fcntl, orig_msvcrt = memory_store.fcntl, memory_store.msvcrt
        try:
            memory_store.fcntl = None
            memory_store.msvcrt = FakeMsvcrt  # type: ignore[assignment]
            memory_store.add_entry(
                self.store_path,
                kind="decision",
                title="Windows lock test",
                summary="Verifies msvcrt.locking fallback acquires and releases.",
            )
        finally:
            memory_store.fcntl = orig_fcntl
            memory_store.msvcrt = orig_msvcrt

        self.assertEqual(calls, [FakeMsvcrt.LK_LOCK, FakeMsvcrt.LK_UNLCK])

    def test_fts5_ranked_query_and_rebuild(self) -> None:
        memory_store.add_entry(
            self.store_path,
            kind="architecture",
            title="Use SQLite FTS5 for memory",
            summary="Provides BM25 ranked full-text search across thousands of entries.",
            tags=["sqlite", "search"],
        )
        memory_store.add_entry(
            self.store_path,
            kind="pattern",
            title="Validate API boundaries",
            summary="Always validate request payloads.",
        )
        db_path = self.store_path.with_suffix(".db")
        self.assertTrue(db_path.exists())

        # Remove .db to verify automatic FTS5 rebuild from memory.json on query
        db_path.unlink()
        hits = memory_store.query_entries(self.store_path, q="BM25 ranked")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["title"], "Use SQLite FTS5 for memory")
        self.assertTrue(db_path.exists())


if __name__ == "__main__":
    unittest.main()
