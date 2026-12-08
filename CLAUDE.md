# Coding Brain (Claude Code Instructions)

Follow the engineering invariants in `AGENTS.md` and `rules/AGENTS.md`:

- **Memory**: Use the `coding-brain-memory` MCP tools (`brain_memory_query`, `brain_memory_add`, `brain_memory_list`) or `python3 scripts/memory_store.py`.
- **Workflow**: Recall Memory → Impact Analysis (`gitnexus` or `rg`) → Plan & Approve → Minimal Implementation & Tests → Security/Diff Review → Capture Memory.
- **Skills**: Load task-specific instructions from `skills/coding-brain/SKILL.md`, `skills/brain-memory/SKILL.md`, and `skills/brain-fullstack/SKILL.md` as needed.
