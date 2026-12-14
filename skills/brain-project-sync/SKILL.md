---
name: brain-project-sync
description: Persistent per-project context, rules, and daily progress tracker for GenZ. Reads docs/PROJECT_CONTEXT.md and docs/PROGRESS.md first so agents skip re-reading the entire codebase, protect production business logic, and track done/in-progress/tomorrow/incoming tasks.
---

# Brain Project Sync (Persistent Context & Daily Progress)

Keep production projects fast to resume, cheap on token limits, and safe from accidental business-logic regressions across sessions.

## 1. Session Start Protocol (Read Context Before Rescanning)

Whenever starting work in any repository:

1. Check for and read these files **before** scanning the codebase:
   - `docs/PROJECT_CONTEXT.md` (confirmed business logic, production invariants, file map, active rules/agents)
   - `docs/PROGRESS.md` (done today, in progress, remaining for tomorrow, incoming tasks, recent decisions)
   - `.genz/RULES.md` (project-specific guardrails, if present)
   - `.genz/memory.json` (via `python3 ~/.gemini/config/plugins/genz/scripts/memory_store.py query --q "<topic>" --limit 5`)
2. Use the file map inside `docs/PROJECT_CONTEXT.md` to open **only** the files relevant to the current task instead of blindly reading the entire repository.
3. If these files do not exist in a project yet, recommend running:
   ```bash
   npx -y @eistiakahmed/genz init
   ```

## 2. Keeping `docs/PROGRESS.md` Current

Maintain `docs/PROGRESS.md` with clear, scannable checklists:

- **Completed Today**: Finished work, exact files touched, and verified test/command status.
- **In Progress**: Active feature or fix and where execution stopped cleanly.
- **Remaining / Next Session**: Unfinished steps queued for the next shift or tomorrow.
- **Incoming / Backlog**: New client requests or bug reports arriving mid-day (logged immediately so nothing gets lost, then interviewed via `brain-interview` before coding).
- **Key Decisions**: Approved Option A/B choices and tradeoffs.

## 3. Token & Production Safety Discipline

- Keep `docs/PROJECT_CONTEXT.md` and `docs/PROGRESS.md` concise and factual (target under 200 lines each; archive old completed items periodically) so startup context stays small and quota-friendly.
- Never overwrite confirmed business rules in `docs/PROJECT_CONTEXT.md` without asking the developer via `brain-interview`.
- Update `docs/PROGRESS.md` right after running `./scripts/gate.sh` (or the project's test suite) at the end of every meaningful task or shift.
