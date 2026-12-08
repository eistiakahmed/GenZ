# GenZ — Feature Specification

## 1. Overview

`genz` is an Antigravity plugin & cross-agent skill bundle that unifies four core engineering pillars into a single, non-conflicting workflow:
1. **Codebase Intelligence & Impact Analysis**
2. **Deep Plan Gate + Subagent-Only Execution Pipeline**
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
| `PLAN_AND_APPROVE` | Produce file-level architectural plan & **stop for explicit user approval** | `Brain Architect` / `genz` skill |
| `IMPLEMENT_AND_TEST` | Delegate modular changes & tests to subagents with `ponytail` minimal diffs | `Brain Implementer` / `workflows/genz_pipeline.py` |
| `REVIEW_AND_VERIFY` | Audit diff for security, edge cases, dead code & test pass (`gstack` + `ponytail`) | `Brain Reviewer` |
| `CAPTURE_MEMORY` | Record durable decisions, patterns, or bugfixes | `scripts/memory_store.py add` |

---

## 3. Memory Store Schema (`version: 1`)

File location:
- **Project scope** (default): `<cwd>/.genz/memory.json` (with legacy `.coding-brain/memory.json` fallback)
- **Global scope**: `~/.genz/memory.json` (with legacy `~/.coding-brain/memory.json` fallback)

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

### Error Boundaries & Concurrency
- **Invalid inputs**: `kind` must be one of `decision`, `bugfix`, `pattern`, `architecture`; `title` and `summary` must be non-empty.
- **Corrupted JSON**: Raises a descriptive `ValueError` with the file path rather than silently overwriting existing data.
- **Crash & concurrency safety**: Acquires an advisory lock (`fcntl.flock` on POSIX, `msvcrt.locking` on Windows) around read-modify-write cycles, writes to a sibling temporary file, flushes with `os.fsync()`, and atomically replaces via `os.replace()`.
- **Missing `gitnexus` index**: Workflows fall back to `rg` symbol search without failing.

---

## 4. Universal Cross-Agent Support

- **Instruction Entrypoints**: `AGENTS.md` (universal), `CLAUDE.md` (Claude Code), `.cursor/rules/genz.mdc` (Cursor), `rules/AGENTS.md` (Antigravity plugin).
- **Installer**: `scripts/install.sh` links skills/plugins into `~/.gemini/config/plugins/genz`, `~/.agents/skills/`, `~/.claude/skills/`, `~/.codex/skills/`, or `.cursor/rules/`.
- **NPX Package (`@eistiakahmed/genz`)**: `package.json` + `bin/cli.mjs` provide zero-dependency `install`, `setup`, `memory`, and `doctor` subcommands via `npx`. Copies files on `install` so ephemeral `npx` cache cleanups never leave broken symlinks (pure skills + CLI, no MCP server required).

---

## 5. Tradeoffs & Decisions

- **Zero-dependency Python stdlib (`sqlite3` FTS5 + JSON) for `memory_store.py`**: Combines human-readable JSON with BM25-ranked SQLite FTS5 indexing out-of-the-box on any machine without `pip install`.
- **Deterministic Shell Guardrails (`hooks.json` + `scripts/gate.sh`)**: Blocks destructive shell commands on `PreToolUse`, syntax-checks edited files on `PostToolUse`, and auto-detects project stacks in `gate.sh`.
- **Doc-to-Skill Scaffolding (`scripts/skill_from_url.py`)**: SSRF-safe HTML extractor that generates `skills/<name>/SKILL.md` from public documentation URLs.
- **Symlinked Plugin Source**: Keeping the repo in `~/.gemini/antigravity/scratch/coding-brain` and symlinking to `~/.gemini/config/plugins/genz` allows clean Git version control and live Antigravity loading simultaneously.
- **Hard Plan Gate + Subagent Execution**: Enforced in `rules/AGENTS.md`, `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/genz.mdc`, and `skills/genz/SKILL.md` so no agent edits code without an approved plan.
