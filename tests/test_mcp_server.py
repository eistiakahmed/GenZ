"""Unit tests for scripts/mcp_server.py."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import mcp_server  # noqa: E402


class TestMcpServer(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_initialize_and_tools_list(self) -> None:
        init_resp = mcp_server.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertIsNotNone(init_resp)
        assert init_resp is not None
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "coding-brain-memory")

        list_resp = mcp_server.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        assert list_resp is not None
        names = [t["name"] for t in list_resp["result"]["tools"]]
        self.assertEqual(names, ["brain_memory_add", "brain_memory_query", "brain_memory_list"])

    def test_add_query_and_list_roundtrip(self) -> None:
        add_resp = mcp_server.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "brain_memory_add",
                    "arguments": {
                        "kind": "architecture",
                        "title": "Expose MCP over stdio",
                        "summary": "Allows Claude, Codex, Cursor, and Antigravity to share memory.",
                        "tags": ["mcp", "universal"],
                    },
                },
            },
            cwd=self.cwd,
        )
        assert add_resp is not None
        self.assertFalse(add_resp["result"]["isError"])

        query_resp = mcp_server.handle_request(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "tools/call",
                "params": {"name": "brain_memory_query", "arguments": {"q": "stdio"}},
            },
            cwd=self.cwd,
        )
        assert query_resp is not None
        entries = json.loads(query_resp["result"]["content"][0]["text"])
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["title"], "Expose MCP over stdio")

    def test_invalid_json_and_unknown_tool_return_errors(self) -> None:
        stdin = io.StringIO("{bad-json\n" + json.dumps({"jsonrpc": "2.0", "id": 9, "method": "tools/call", "params": {"name": "nope", "arguments": {}}}) + "\n")
        stdout = io.StringIO()
        mcp_server.serve(stdin=stdin, stdout=stdout, cwd=self.cwd)

        lines = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
        self.assertEqual(lines[0]["error"]["code"], -32700)
        self.assertTrue(lines[1]["result"]["isError"])


if __name__ == "__main__":
    unittest.main()
