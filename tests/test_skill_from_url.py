"""Unit tests for scripts/skill_from_url.py."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import skill_from_url  # noqa: E402


class TestSkillFromUrl(unittest.TestCase):
    def test_render_and_write_skill(self) -> None:
        html = """
        <html>
          <head><title>FastAPI Guide</title><script>ignored()</script></head>
          <body>
            <h1>Getting Started</h1>
            <p>Install FastAPI and Uvicorn.</p>
            <h2>Path Parameters</h2>
            <p>Use Python type hints for validation.</p>
          </body>
        </html>
        """
        with tempfile.TemporaryDirectory() as tmp:
            out = skill_from_url.write_skill(Path(tmp), "https://example.com/docs", html)
            self.assertTrue(out.exists())
            self.assertEqual(out.parent.name, "fastapi-guide")
            text = out.read_text(encoding="utf-8")
            self.assertIn("name: fastapi-guide", text)
            self.assertIn("- Getting Started", text)
            self.assertNotIn("ignored()", text)

    def test_validate_public_url_blocks_localhost_and_bad_scheme(self) -> None:
        with self.assertRaises(ValueError):
            skill_from_url.validate_public_url("file:///etc/passwd")
        with self.assertRaises(ValueError):
            skill_from_url.validate_public_url("http://127.0.0.1:8080/secret")


if __name__ == "__main__":
    unittest.main()
