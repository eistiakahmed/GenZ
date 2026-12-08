#!/usr/bin/env bash
# Lightweight PostToolUse syntax check for modified Python/JS/Shell files.
set -euo pipefail

PAYLOAD="$(cat || true)"
[ -z "$PAYLOAD" ] && exit 0

FILE_PATH="$(printf '%s' "$PAYLOAD" | python3 -c '
import json, sys
try:
    data = json.loads(sys.stdin.read())
    inp = data.get("tool_input") or data.get("arguments") or {}
    print(inp.get("file_path") or inp.get("Path") or inp.get("path") or "")
except Exception:
    print("")
' 2>/dev/null || true)"

[ -z "$FILE_PATH" ] || [ ! -f "$FILE_PATH" ] && exit 0

case "$FILE_PATH" in
  *.py)
    python3 -m py_compile "$FILE_PATH"
    ;;
  *.mjs|*.js)
    command -v node >/dev/null 2>&1 && node --check "$FILE_PATH"
    ;;
  *.sh)
    bash -n "$FILE_PATH"
    ;;
esac

exit 0
