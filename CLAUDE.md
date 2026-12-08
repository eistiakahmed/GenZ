# GenZ (Claude Code Instructions)

Follow the engineering invariants in `AGENTS.md` and `rules/AGENTS.md`:

- **Memory**: Use `python3 scripts/memory_store.py` (or `npx -y github:eistiakahmed/GenZ memory`) as instructed by `skills/brain-memory/SKILL.md`.
- **Hard Plan Gate**: Always present a deep architectural plan (files, schemas, contracts, edge cases, verification) and wait for explicit user approval before editing any code.
- **Iterative Clarification & Zero Hallucination**: If requirements are unclear, keep asking clarifying questions until understood; only cite directly observed files/outputs and verify with `./scripts/gate.sh`.
- **Subagent-First Execution**: Once approved, delegate research (`brain-architect`), implementation/tests (`brain-implementer`), and review (`brain-reviewer`) to subagents (Task/Agent tool) in parallel where possible.
- **Workflow**: Recall Memory → Impact Analysis (`gitnexus` or `rg`) → Deep Plan & User Approval → Subagent Implementation & Tests → Subagent Security/Diff Review → Capture Memory.
- **Skills**: Load task-specific instructions from `skills/genz/SKILL.md`, `skills/brain-memory/SKILL.md`, and `skills/brain-fullstack/SKILL.md` as needed.
