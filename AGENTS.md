# Coding Brain — Universal Agent Invariants

This project follows **Coding Brain** engineering standards across all coding agents (Antigravity, Codex, Gemini CLI, Claude Code, Cursor, Windsurf):

1. **Recall & Read Docs First**: Query `python3 scripts/memory_store.py query` and read existing `docs/` (`docs/features/`, `docs/legacy/`, `docs/issues/`) before planning or editing.
2. **Impact Before Editing**: Trace callers, tests, and dependents before modifying shared interfaces (`gitnexus impact` if indexed, otherwise `rg`).
3. **Deep Plan Before Coding (Hard Gate)**: NEVER create, edit, or delete files before presenting a deep architectural plan (files affected, data models, API contracts, blast radius, error boundaries, and verification commands) and receiving **explicit user approval**.
4. **Subagent-Only Execution**: Once approved, delegate all research/impact (`brain-architect`), implementation/tests (`brain-implementer`), and review (`brain-reviewer`) to subagents (in parallel for independent modules) rather than doing heavy execution in the main context.
4. **Smallest Complete Change**: Avoid speculative abstractions, dead code, or duplicate logic; keep diffs minimal and strictly typed/validated at boundaries.
5. **Verify After Last Edit**: Run relevant tests/linters after the final edit; never claim completion from stale results.
6. **Capture Learnings & Sync Docs**: Update `docs/` (`docs/DOCUMENTATION_STANDARD.md`) before and after execution, and record durable learnings via `python3 scripts/memory_store.py add`.
7. **Auto-Skill Routing**: Automatically match the user's natural-language request to the right skill in `skills/` (or installed skills) without requiring manual `/skill-name` commands.
8. **Iterative Clarification Gate**: If requirements or business flows are ambiguous, keep asking targeted clarifying questions until 100% clear—never guess.
9. **Zero-Hallucination Verification**: Only report file paths, symbols, and test outputs directly observed in tool output; run `./scripts/gate.sh` after the final edit.
