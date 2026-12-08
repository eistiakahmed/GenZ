#!/usr/bin/env bash
# Deterministic PreToolUse safety guardrail for GenZ.
# Reads tool payload from stdin (if provided) and blocks catastrophic commands.
set -euo pipefail

PAYLOAD="$(cat || true)"
[ -z "$PAYLOAD" ] && exit 0

# Block catastrophic filesystem wipes, unguarded force-pushes to main/master, and destructive SQL drops.
if printf '%s' "$PAYLOAD" | grep -qiE '(rm\s+-rf\s+/(\s|$|\*|["'\''])|mkfs\.|dd\s+if=.*of=/dev/|DROP\s+(DATABASE|SCHEMA)\b|git\s+push\s+.*--force.*\b(main|master)\b)'; then
  echo "GenZ PreToolUse hook blocked a potentially destructive command." >&2
  exit 2
fi

exit 0
