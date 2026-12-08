# Coding Brain — Universal Agent Invariants

This project follows **Coding Brain** engineering standards across all coding agents (Antigravity, Codex, Gemini CLI, Claude Code, Cursor, Windsurf):

1. **Recall Before Reinventing**: Query `scripts/memory_store.py query` (or the `brain_memory_query` MCP tool) for prior architectural decisions or bug root causes on the modules you touch.
2. **Impact Before Editing**: Trace callers, tests, and dependents before modifying shared interfaces (`gitnexus impact` if indexed, otherwise `rg`).
3. **Plan Before Coding**: Present a clear architectural plan (files, contracts, edge cases) and get user approval before writing production code.
4. **Smallest Complete Change**: Avoid speculative abstractions, dead code, or duplicate logic; keep diffs minimal and strictly typed/validated at boundaries.
5. **Verify After Last Edit**: Run relevant tests/linters after the final edit; never claim completion from stale results.
6. **Capture Durable Learnings**: Record non-obvious bug root causes or architectural decisions via `scripts/memory_store.py add` (or `brain_memory_add` MCP tool) at task completion.
7. **Auto-Skill Routing**: Automatically match the user's natural-language request to the right skill in `skills/` (or installed skills) without requiring manual `/skill-name` commands.
