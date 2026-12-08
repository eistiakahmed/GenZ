#!/usr/bin/env python3
"""Zero-dependency stdio MCP server exposing Coding Brain persistent memory."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, TextIO

sys.path.insert(0, str(Path(__file__).resolve().parent))
import memory_store  # noqa: E402

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "coding-brain-memory", "version": "1.0.0"}

TOOLS: list[dict[str, Any]] = [
    {
        "name": "brain_memory_add",
        "description": "Record a durable architectural decision, bug root-cause, or pattern.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "kind": {
                    "type": "string",
                    "enum": list(memory_store.VALID_KINDS),
                    "description": "Entry category.",
                },
                "title": {"type": "string", "description": "Short title (<= 120 chars)."},
                "summary": {"type": "string", "description": "Detailed rationale or root cause."},
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional tags.",
                },
                "files": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional related file paths.",
                },
                "scope": {
                    "type": "string",
                    "enum": ["project", "global"],
                    "default": "project",
                },
            },
            "required": ["kind", "title", "summary"],
        },
    },
    {
        "name": "brain_memory_query",
        "description": "Search Coding Brain memory for prior decisions, patterns, or bugfixes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "q": {"type": "string", "default": "", "description": "Search substring."},
                "kind": {
                    "type": "string",
                    "enum": list(memory_store.VALID_KINDS),
                    "description": "Optional kind filter.",
                },
                "limit": {"type": "integer", "default": 10, "minimum": 1},
                "scope": {
                    "type": "string",
                    "enum": ["project", "global"],
                    "default": "project",
                },
            },
        },
    },
    {
        "name": "brain_memory_list",
        "description": "List recent Coding Brain memory entries.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "default": 20, "minimum": 1},
                "scope": {
                    "type": "string",
                    "enum": ["project", "global"],
                    "default": "project",
                },
            },
        },
    },
]


def _tool_result(payload: Any, *, is_error: bool = False) -> dict[str, Any]:
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2, ensure_ascii=False)
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def _call_tool(name: str, arguments: dict[str, Any], cwd: Path | None = None) -> dict[str, Any]:
    scope = str(arguments.get("scope", "project"))
    try:
        path = memory_store.resolve_store_path(scope, cwd=cwd)
        if name == "brain_memory_add":
            entry = memory_store.add_entry(
                path,
                kind=str(arguments.get("kind", "")),
                title=str(arguments.get("title", "")),
                summary=str(arguments.get("summary", "")),
                tags=[str(t) for t in arguments.get("tags", [])],
                files=[str(f) for f in arguments.get("files", [])],
            )
            return _tool_result(entry)
        if name == "brain_memory_query":
            results = memory_store.query_entries(
                path,
                q=str(arguments.get("q", "")),
                kind=arguments.get("kind"),
                limit=int(arguments.get("limit", 10)),
            )
            return _tool_result(results)
        if name == "brain_memory_list":
            results = memory_store.query_entries(
                path,
                limit=int(arguments.get("limit", 20)),
            )
            return _tool_result(results)
        return _tool_result(f"Unknown tool: {name}", is_error=True)
    except (ValueError, TypeError) as exc:
        return _tool_result(f"error: {exc}", is_error=True)


def handle_request(request: dict[str, Any], cwd: Path | None = None) -> dict[str, Any] | None:
    """Process one JSON-RPC 2.0 request and return a response dict (or None for notifications)."""
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params") or {}

    if not isinstance(method, str):
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32600, "message": "Invalid Request: missing method"},
        }

    # Notifications have no id and expect no response.
    if req_id is None:
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        if not isinstance(params, dict) or not isinstance(params.get("name"), str):
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": "Invalid params: tool name required"},
            }
        args = params.get("arguments") or {}
        if not isinstance(args, dict):
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": "Invalid params: arguments must be an object"},
            }
        return {"jsonrpc": "2.0", "id": req_id, "result": _call_tool(params["name"], args, cwd=cwd)}

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def serve(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout, cwd: Path | None = None) -> None:
    """Read newline-delimited JSON-RPC messages from stdin and write responses to stdout."""
    for raw_line in stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            resp: dict[str, Any] | None = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
        else:
            if not isinstance(req, dict):
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32600, "message": "Invalid Request"},
                }
            else:
                resp = handle_request(req, cwd=cwd)

        if resp is not None:
            stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            stdout.flush()


if __name__ == "__main__":
    serve()
