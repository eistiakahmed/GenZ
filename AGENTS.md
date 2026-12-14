# GenZ v2.1 — Universal Agent Invariants & Auto-Router

Follow these invariants across **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**:

1. **Read Project Context & Memory First**: Read `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md` (`skills/brain-project-sync/SKILL.md`), and query `python3 scripts/memory_store.py query` before scanning the repo.
2. **Zero Self-Invented Business Logic**: Run `skills/brain-interview/SKILL.md` on features, logic/DB/auth changes, or ambiguous bugs—ask questions, compare Option A/B tradeoffs, and wait for explicit approval before planning logic.
3. **Task-Size Triage**: Execute quick 1-2 line ambiguity-free fixes inline; enforce `skills/brain-safety-plan/SKILL.md` + subagents (`agents/brain-*.md`) on heavy or risky tasks.
4. **Impact Before Editing**: Trace callers and tests (`gitnexus impact` or `grep -rn`) before modifying shared interfaces.
5. **Pre-Work Doc & Strict 3-Step Safety Plan**: Audit -> Regression Risk Report & Preservation Guarantee -> Step-by-Step Plan (`docs/`), then **PAUSE** until user confirms ("Proceed" / "Approved").
6. **Verify & Sync Progress**: Run `./scripts/gate.sh` after the final edit, cite only observed outputs, update `docs/PROGRESS.md`, and run `python3 scripts/memory_store.py add`.
7. **Always-On Auto-Router (Zero `/skill-name`)**: `genz`, `brain-interview`, `brain-project-sync`, `brain-safety-plan`, `brain-mentor`, `brain-fde`, `brain-architect-system`, `brain-design`, `brain-backend`, `brain-sql`, `brain-fullstack`, `brain-ai`, `brain-devops`, `brain-security`, `brain-debug`, `brain-testing`, `brain-performance`, `brain-git`, `brain-memory`, `brain-skill-maker`.
8. **Companion Synergy**: `GenZ` owns interview/context/gate/memory; coordinate `ponytail` (minimal diffs), `superpowers` (TDD/worktrees), `impeccable` (UI craft), `ecc-fullstack-kit` (stack patterns), `gstack` (PR/QA/ship), `security-audit-skill` (security), `gsd-core` (roadmaps), `rea` (reverse-eng).
