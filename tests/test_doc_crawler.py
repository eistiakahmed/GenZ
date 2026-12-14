"""Unit tests for scripts/doc_crawler.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import doc_crawler  # noqa: E402


class TestDocCrawler(unittest.TestCase):
    def test_multi_page_crawl_and_auto_register(self) -> None:
        site = {
            "https://docs.example.com/guide/index.html": (
                "<html><head><title>Acme SDK</title></head><body>"
                "<h1>Intro</h1><p>Welcome to Acme SDK.</p>"
                '<a href="/guide/auth.html">Auth</a>'
                '<a href="https://other.com/ignore">External</a>'
                '<a href="/blog/post">Out of prefix</a>'
                "</body></html>"
            ),
            "https://docs.example.com/guide/auth.html": (
                "<html><head><title>Auth Guide</title></head><body>"
                "<h2>OAuth2</h2><p>Use short-lived JWT tokens.</p>"
                "</body></html>"
            ),
        }

        pages = doc_crawler.crawl_docs(
            "https://docs.example.com/guide/index.html",
            max_pages=5,
            max_depth=2,
            fetcher=lambda u: site[u],
        )
        self.assertEqual(len(pages), 2)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            router = root / "skills" / "genz" / "SKILL.md"
            router.parent.mkdir(parents=True, exist_ok=True)
            router.write_text("# Router\n| Domain | Skill |\n", encoding="utf-8")

            out = doc_crawler.write_crawled_skill(
                root,
                "https://docs.example.com/guide/index.html",
                pages,
                name="acme-sdk",
                register=True,
            )
            self.assertTrue(out.exists())
            content = out.read_text(encoding="utf-8")
            self.assertIn("name: acme-sdk", content)
            self.assertIn("OAuth2", content)
            self.assertIn("skills/acme-sdk/SKILL.md", router.read_text(encoding="utf-8"))

    def test_parse_sitemap_urls_filters_host_and_prefix(self) -> None:
        xml = """<?xml version="1.0" encoding="UTF-8"?>
        <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
          <url><loc>https://docs.example.com/guide/start</loc></url>
          <url><loc>https://docs.example.com/blog/news</loc></url>
          <url><loc>https://evil.com/guide/start</loc></url>
        </urlset>"""
        urls = doc_crawler.parse_sitemap_urls(xml, host="docs.example.com", path_prefix="/guide/")
        self.assertEqual(urls, ["https://docs.example.com/guide/start"])

    def test_crawl_docs_with_sitemap_seeds_urls_and_handles_missing_sitemap(self) -> None:
        site = {
            "https://docs.example.com/sitemap.xml": """<?xml version="1.0" encoding="UTF-8"?>
            <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
              <url><loc>https://docs.example.com/guide/api.html</loc></url>
              <url><loc>https://docs.example.com/blog/other.html</loc></url>
            </urlset>""",
            "https://docs.example.com/guide/index.html": "<html><head><title>Home</title></head><body><p>Index</p></body></html>",
            "https://docs.example.com/guide/api.html": "<html><head><title>API</title></head><body><p>Endpoints</p></body></html>",
        }
        pages = doc_crawler.crawl_docs(
            "https://docs.example.com/guide/index.html",
            max_pages=5,
            max_depth=0,
            use_sitemap=True,
            fetcher=lambda u: site[u],
        )
        self.assertEqual([p["url"] for p in pages], [
            "https://docs.example.com/guide/index.html",
            "https://docs.example.com/guide/api.html",
        ])

        def no_sitemap(url: str) -> str:
            if url.endswith("/sitemap.xml"):
                raise RuntimeError("404")
            return site[url]

        fallback_pages = doc_crawler.crawl_docs(
            "https://docs.example.com/guide/index.html",
            max_pages=5,
            max_depth=0,
            use_sitemap=True,
            fetcher=no_sitemap,
        )
        self.assertEqual([p["url"] for p in fallback_pages], ["https://docs.example.com/guide/index.html"])


if __name__ == "__main__":
    unittest.main()
