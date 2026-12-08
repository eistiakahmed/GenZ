# Coding Brain — Feature Specification

## 1. Overview

`coding-brain` is an Antigravity plugin that unifies four core engineering pillars into a single, non-conflicting workflow:
1. **Codebase Intelligence & Impact Analysis**
2. **Autonomous Plan → Implement → Test → Review Pipeline**
3. **Persistent Cross-Session Memory**
4. **Full-Stack Backend & UI/UX Architecture Routing**

---

## 2. State Machine

```text
[RECALL_MEMORY] -> [IMPACT_ANALYSIS] -> [PLAN_AND_APPROVE] -> [IMPLEMENT_AND_TEST] -> [REVIEW_AND_VERIFY] -> [CAPTURE_MEMORY]
```

| State | Responsibility | Primary Tool / Asset |
| :--- | :--- | :--- |
| `RECALL_MEMORY` | Load relevant project/global decisions & past bug root causes | `scripts/memory_store.py query` |
| `IMPACT_ANALYSIS` | Map callers, dependents, and blast radius before editing | `gitnexus impact` or `rg` fallback |
| `PLAN_AND_APPROVE` | Produce file-level architectural plan & await user approval | `brain-architect` / `coding-brain` skill |
| `IMPLEMENT_AND_TEST` | Implement modular changes with strict validation, `ponytail` minimal diffs & tests | `brain-implementer` / `workflows/coding_brain_pipeline.py` |
| `REVIEW_AND_VERIFY` | Audit diff for security, edge cases, dead code & test pass (`gstack` + `ponytail`) | `brain-reviewer` |
| `CAPTURE_MEMORY` | Record durable decisions, patterns, or bugfixes | `scripts/memory_store.py add` |

---

## 3. Memory Store Schema (`version: 1`)

File location:
- **Project scope** (default): `<cwd>/.coding-brain/memory.json`
- **Global scope**: `~/.coding-brain/memory.json`

```json
{
  "version": 1,
  "entries": [
    {
      "id": "a1b2c3d4e5f6",
      "kind": "decision | bugfix | pattern | architecture",
      "title": "Concise title (<= 120 chars)",
      "summary": "Detailed rationale, root cause, or pattern",
      "tags": ["tag1", "tag2"],
      "files": ["relative/path.py"],
      "created_at": "2026-12-08T13:45:00Z"
    }
  ]
}
```

### Error Boundaries
- **Invalid inputs**: `kind` must be one of `decision`, `bugfix`, `pattern`, `architecture`; `title` and `summary` must be non-empty.
- **Corrupted JSON**: Raises a descriptive `ValueError` with the file path rather than silently overwriting existing data.
- **Crash safety**: Writes to a sibling temporary file in the same directory, flushes, and atomically replaces via `os.replace()`.
- **Missing `gitnexus` index**: Workflows fall back to `rg` symbol search without failing.

---

## 5. Universal Cross-Agent Support

- **Instruction Entrypoints**: `AGENTS.md` (universal), `CLAUDE.md` (Claude Code), `.cursor/rules/coding-brain.mdc` (Cursor), `rules/AGENTS.md` (Antigravity plugin).
- **Installer**: `scripts/install.sh` links skills/plugins into `~/.gemini/config/plugins/`, `~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, or `.cursor/rules/`.
- **Stdio MCP Server**: `scripts/mcp_server.py` implements JSON-RPC 2.0 (`initialize`, `tools/list`, `tools/call`) exposing `brain_memory_add`, `brain_memory_query`, and `brain_memory_list` for any MCP client.
- **NPX Package (`@eistiakahmed/coding-brain`)**: `package.json` + `bin/cli.mjs` provide zero-dependency `install`, `mcp`, `memory`, and `doctor` subcommands via `npx`. Copies files on `install` so ephemeral `npx` cache cleanups never leave broken symlinks.

- **Zero-dependency Python stdlib for `memory_store.py`**: Chosen over SQLite/external vector DBs so the plugin works out-of-the-box on any machine without `pip install`. Can be upgraded to SQLite FTS5 later behind the same CLI contract.
- **Symlinked Plugin Source**: Keeping the repo in `~/.gemini/antigravity/scratch/coding-brain` and symlinking to `~/.gemini/config/plugins/coding-brain` allows clean Git version control and live Antigravity loading simultaneously.
