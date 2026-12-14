#!/usr/bin/env python3
"""SSRF-safe multi-page documentation crawler & auto-skill maker for GenZ."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from collections import deque
from html.parser import HTMLParser
from pathlib import Path
from typing import Callable
from urllib.parse import urldefrag, urljoin, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import skill_from_url  # noqa: E402

MAX_PAGE_EXCERPT = 1200
MAX_TOTAL_EXCERPT = 12000


class _LinkExtractor(HTMLParser):
    """Collects href targets from anchor tags."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        for k, v in attrs:
            if k.lower() == "href" and v:
                self.links.append(v)


def extract_same_origin_links(base_url: str, html: str, path_prefix: str = "") -> list[str]:
    """Return normalized same-origin http(s) links matching optional path_prefix."""
    parser = _LinkExtractor()
    parser.feed(html)
    base_parsed = urlparse(base_url)
    seen: set[str] = set()
    results: list[str] = []

    for href in parser.links:
        joined, _ = urldefrag(urljoin(base_url, href))
        p = urlparse(joined)
        if p.scheme not in {"http", "https"}:
            continue
        if p.netloc != base_parsed.netloc:
            continue
        if path_prefix and not p.path.startswith(path_prefix):
            continue
        if any(p.path.lower().endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".gif", ".svg", ".pdf", ".zip", ".css", ".js")):
            continue
        if joined not in seen:
            seen.add(joined)
            results.append(joined)
    return results


def parse_sitemap_urls(xml_text: str, host: str, path_prefix: str = "", limit: int = 20) -> list[str]:
    """Extract same-host URLs from a sitemap.xml payload."""
    urls: list[str] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return urls
    for elem in root.iter():
        if elem.tag.endswith("loc") and elem.text:
            candidate = elem.text.strip()
            p = urlparse(candidate)
            if p.scheme in {"http", "https"} and p.netloc == host:
                if not path_prefix or p.path.startswith(path_prefix):
                    urls.append(candidate)
                    if len(urls) >= limit:
                        break
    return urls


def crawl_docs(
    start_url: str,
    *,
    max_pages: int = 10,
    max_depth: int = 2,
    use_sitemap: bool = False,
    fetcher: Callable[[str], str] = skill_from_url.fetch_html,
) -> list[dict[str, object]]:
    """Breadth-first crawl of same-origin docs pages returning structured page summaries."""
    if max_pages <= 0:
        raise ValueError("max_pages must be positive")
    if max_depth < 0:
        raise ValueError("max_depth must be >= 0")

    seed_parsed = urlparse(start_url)
    path_prefix = seed_parsed.path.rsplit("/", 1)[0] + "/" if "/" in seed_parsed.path else "/"
    start_clean = urldefrag(start_url)[0]
    queue: deque[tuple[str, int]] = deque([(start_clean, 0)])
    queued: set[str] = {start_clean}
    if use_sitemap and seed_parsed.scheme in {"http", "https"} and seed_parsed.netloc:
        sitemap_url = f"{seed_parsed.scheme}://{seed_parsed.netloc}/sitemap.xml"
        try:
            xml_text = fetcher(sitemap_url)
        except Exception:
            xml_text = ""
        if xml_text:
            for s_url in parse_sitemap_urls(xml_text, host=seed_parsed.netloc, path_prefix=path_prefix, limit=max_pages):
                clean_s = urldefrag(s_url)[0]
                if clean_s not in queued:
                    queued.add(clean_s)
                    queue.append((clean_s, 0))
    visited: set[str] = set()
    pages: list[dict[str, object]] = []

    while queue and len(pages) < max_pages:
        url, depth = queue.popleft()
        if url in visited:
            continue
        visited.add(url)
        try:
            html = fetcher(url)
        except Exception:
            if not pages:
                raise
            continue

        extractor = skill_from_url._DocExtractor()
        extractor.feed(html)
        title = " ".join(extractor.title_parts).strip() or url
        excerpt = " ".join(extractor.text_parts)[:MAX_PAGE_EXCERPT]
        pages.append({"url": url, "title": title, "headings": extractor.headings[:10], "excerpt": excerpt})

        if depth < max_depth and len(pages) < max_pages:
            for nxt in extract_same_origin_links(url, html, path_prefix=path_prefix):
                if nxt not in visited and nxt not in queued:
                    queued.add(nxt)
                    queue.append((nxt, depth + 1))

    return pages


def render_crawled_skill(start_url: str, pages: list[dict[str, object]], name: str | None = None) -> tuple[str, str]:
    """Render a multi-page crawled documentation set into a valid SKILL.md."""
    if not pages:
        raise ValueError("No pages were crawled")
    primary_title = str(pages[0]["title"])
    skill_name = skill_from_url.slugify(name or primary_title)

    sections: list[str] = []
    total_chars = 0
    for page in pages:
        p_title = str(page["title"])
        p_url = str(page["url"])
        headings = [str(h) for h in page.get("headings", [])]  # type: ignore[union-attr]
        excerpt = str(page["excerpt"])
        headings_md = "\n".join(f"- {h}" for h in headings) if headings else "- Overview"
        chunk = f"### {p_title}\nSource: {p_url}\n\n{headings_md}\n\n{excerpt}\n"
        if total_chars + len(chunk) > MAX_TOTAL_EXCERPT:
            break
        sections.append(chunk)
        total_chars += len(chunk)

    body = "\n".join(sections)
    content = f"""---
name: {skill_name}
description: Auto-generated multi-page documentation skill from {start_url} ({len(pages)} pages crawled). Use when working with {primary_title}.
---

# {primary_title}

Crawled from: {start_url} ({len(pages)} pages)

## Extracted Documentation Reference

{body}
"""
    return skill_name, content


def register_skill_in_router(repo_root: Path, skill_name: str, source_url: str) -> bool:
    """Append a routing row to skills/genz/SKILL.md if not already registered."""
    router = repo_root / "skills" / "genz" / "SKILL.md"
    if not router.exists():
        return False
    text = router.read_text(encoding="utf-8")
    skill_ref = f"skills/{skill_name}/SKILL.md"
    if skill_ref in text:
        return False
    row = f"| **{skill_name}** (Auto-Generated) | `{skill_ref}` (from {source_url}) |\n"
    router.write_text(text.rstrip() + "\n" + row, encoding="utf-8")
    return True


def write_crawled_skill(
    out_root: Path,
    start_url: str,
    pages: list[dict[str, object]],
    *,
    name: str | None = None,
    register: bool = False,
) -> Path:
    """Write skills/<slug>/SKILL.md and optionally register it in GenZ auto-routing."""
    skill_name, content = render_crawled_skill(start_url, pages, name=name)
    skill_dir = out_root / "skills" / skill_name
    skill_dir.mkdir(parents=True, exist_ok=True)
    target = skill_dir / "SKILL.md"
    target.write_text(content, encoding="utf-8")
    if register:
        register_skill_in_router(out_root, skill_name, start_url)
    return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Crawl multi-page documentation into a GenZ SKILL.md")
    parser.add_argument("url", help="Public http(s) documentation root URL")
    parser.add_argument("--name", default=None, help="Optional kebab-case skill name")
    parser.add_argument("--max-pages", type=int, default=10, help="Maximum pages to crawl (default: 10)")
    parser.add_argument("--max-depth", type=int, default=2, help="Maximum link depth (default: 2)")
    parser.add_argument("--out-dir", default=".", help="Repo root where skills/<name>/SKILL.md is written")
    parser.add_argument("--sitemap", action="store_true", help="Seed crawl queue from /sitemap.xml")
    parser.add_argument("--register", action="store_true", help="Register new skill in skills/genz/SKILL.md")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        pages = crawl_docs(
            args.url,
            max_pages=args.max_pages,
            max_depth=args.max_depth,
            use_sitemap=args.sitemap,
        )
        target = write_crawled_skill(
            Path(args.out_dir).resolve(),
            args.url,
            pages,
            name=args.name,
            register=args.register,
        )
        print(f"Crawled {len(pages)} page(s) -> {target}")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
