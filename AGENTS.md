# GenZ v2.0 — Universal Agent Invariants & Auto-Router

Follow these invariants across **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**:

1. **Recall & Read Docs First**: Query `python3 scripts/memory_store.py query` and read existing `docs/` before planning or editing.
2. **Iterative Clarification Gate**: Keep asking targeted clarifying questions whenever requirements or business flows are unclear—never guess.
3. **Impact Before Editing**: Trace callers and tests (`gitnexus impact` or `rg`) before modifying shared interfaces.
4. **Pre-Work Doc & Strict 3-Step Safety Plan (Hard Barrier)**: Follow `skills/brain-safety-plan/SKILL.md` (Codebase Audit → Regression Risk Report & Preservation Guarantee → Step-by-Step Plan), write/update `docs/`, and **PAUSE** until the user explicitly confirms ("Proceed" / "Approved").
5. **Principal Engineer & Teacher Mode**: Explain *why* decisions matter, compare Option A vs. Option B tradeoffs, and flag risks early (`skills/brain-mentor/SKILL.md`).
6. **Subagent-Only Execution & Minimal Diffs**: Delegate research/implementation/review to `agents/brain-*.md` with minimal, validated diffs.
7. **Zero-Hallucination Verification**: Cite only directly observed files/outputs; run `./scripts/gate.sh` after the final edit.
8. **Post-Work Doc & Memory Sync**: Sync `docs/` and record durable learnings via `python3 scripts/memory_store.py add`.
9. **Always-On Auto-Routing**: Automatically read the matching built-in skill in `skills/` (`genz`, `brain-safety-plan`, `brain-mentor`, `brain-fde`, `brain-architect-system`, `brain-design`, `brain-backend`, `brain-sql`, `brain-fullstack`, `brain-devops`, `brain-security`, `brain-debug`, `brain-testing`, `brain-performance`, `brain-ai`, `brain-git`, `brain-memory`, `brain-skill-maker`) without requiring `/skill-name`.
