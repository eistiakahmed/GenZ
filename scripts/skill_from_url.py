#!/usr/bin/env python3
"""Generate a GenZ SKILL.md scaffold from a documentation URL (SSRF-safe, stdlib-only)."""

from __future__ import annotations

import argparse
import ipaddress
import re
import socket
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

MAX_BYTES = 512_000
MAX_EXCERPT_CHARS = 4000


class _DocExtractor(HTMLParser):
    """Minimal HTML-to-text extractor skipping script/style tags."""

    def __init__(self) -> None:
        super().__init__()
        self.skip_depth = 0
        self.in_title = False
        self.in_heading = False
        self.title_parts: list[str] = []
        self.headings: list[str] = []
        self.text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        low = tag.lower()
        if low in {"script", "style", "noscript", "svg"}:
            self.skip_depth += 1
        elif low == "title":
            self.in_title = True
        elif low in {"h1", "h2", "h3"}:
            self.in_heading = True

    def handle_endtag(self, tag: str) -> None:
        low = tag.lower()
        if low in {"script", "style", "noscript", "svg"} and self.skip_depth > 0:
            self.skip_depth -= 1
        elif low == "title":
            self.in_title = False
        elif low in {"h1", "h2", "h3"}:
            self.in_heading = False

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        cleaned = " ".join(data.split())
        if not cleaned:
            return
        if self.in_title:
            self.title_parts.append(cleaned)
        if self.in_heading and len(self.headings) < 15:
            self.headings.append(cleaned)
        self.text_parts.append(cleaned)


def slugify(value: str) -> str:
    """Convert a string into a safe lowercase kebab-case skill name."""
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug[:48] or "custom-doc-skill"


def validate_public_url(url: str) -> str:
    """Ensure URL is http/https and does not resolve to private/loopback IPs."""
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError(f"Invalid URL '{url}': expected http:// or https://")

    try:
        infos = socket.getaddrinfo(parsed.hostname, None)
    except socket.gaierror as exc:
        raise ValueError(f"Could not resolve host '{parsed.hostname}': {exc}") from exc

    for info in infos:
        ip_str = info[4][0]
        ip_obj = ipaddress.ip_address(ip_str)
        if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local or ip_obj.is_reserved:
            raise ValueError(f"Blocked non-public IP '{ip_str}' for host '{parsed.hostname}'")
    return url


def fetch_html(url: str, timeout: int = 15) -> str:
    """Fetch HTML content safely with size and timeout caps."""
    safe_url = validate_public_url(url)
    req = urllib.request.Request(safe_url, headers={"User-Agent": "GenZ-SkillGenerator/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(MAX_BYTES)
        return raw.decode("utf-8", errors="replace")


def render_skill_markdown(url: str, html: str, name: str | None = None) -> tuple[str, str]:
    """Extract doc structure from HTML and return (skill_slug, SKILL.md content)."""
    extractor = _DocExtractor()
    extractor.feed(html)
    doc_title = " ".join(extractor.title_parts).strip() or urlparse(url).hostname or "Custom Skill"
    skill_name = slugify(name or doc_title)

    headings_md = "\n".join(f"- {h}" for h in extractor.headings) if extractor.headings else "- General Reference"
    body_text = " ".join(extractor.text_parts)[:MAX_EXCERPT_CHARS]

    content = f"""---
name: {skill_name}
description: Domain skill generated from {url} ({doc_title}). Use when working with {doc_title}.
---

# {doc_title}

Source: {url}

## Key Topics
{headings_md}

## Extracted Reference Summary
{body_text}
"""
    return skill_name, content


def write_skill(out_root: Path, url: str, html: str, name: str | None = None) -> Path:
    """Render and write skills/<skill_name>/SKILL.md under out_root."""
    skill_name, content = render_skill_markdown(url, html, name=name)
    skill_dir = out_root / "skills" / skill_name
    skill_dir.mkdir(parents=True, exist_ok=True)
    target = skill_dir / "SKILL.md"
    target.write_text(content, encoding="utf-8")
    return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a GenZ SKILL.md from a documentation URL")
    parser.add_argument("url", help="Public http(s) documentation URL")
    parser.add_argument("--name", default=None, help="Optional kebab-case skill name override")
    parser.add_argument("--out-dir", default=".", help="Repository root where skills/<name>/SKILL.md is written")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        html = fetch_html(args.url)
        target = write_skill(Path(args.out_dir).resolve(), args.url, html, name=args.name)
        print(f"Generated skill: {target}")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
