# Coding Brain

A unified **Code Agents Engineering** plugin for Google Antigravity. It coordinates codebase impact analysis, persistent cross-session memory, multi-agent planning/implementation/review pipelines, and full-stack architecture without loading conflicting workflows.

## Features

- **Codebase Intelligence & Impact Analysis**: Uses GitNexus (`analyze`, `impact`, `detect-changes`) when indexed, with automatic `rg` symbol-search fallback.
- **Persistent Cross-Session Memory** (`scripts/memory_store.py`): Zero-dependency Python CLI storing architectural decisions, bug root-causes, and repo patterns in `.coding-brain/memory.json` (project) or `~/.coding-brain/memory.json` (global) with atomic writes.
- **Multi-Agent Pipeline** (`workflows/coding_brain_pipeline.py` & `agents/`):
  - `brain-architect` (read-only impact & architecture)
  - `brain-implementer` (TDD & clean implementation)
  - `brain-reviewer` (pre-landing security, edge-case & diff review)
- **Full-Stack & UI/UX Routing** (`skills/brain-fullstack/SKILL.md`): Bridges backend patterns (`ecc-fullstack-kit`) and UI craft (`uizze`, `unslop`, `interfaces-dev`).
- **Complete Installed Skills Index** ([`docs/INSTALLED_SKILLS_INDEX.md`](docs/INSTALLED_SKILLS_INDEX.md)): Full catalog and routing map across all installed Antigravity plugins and built-in skills.

## Installation (Antigravity)

```bash
git clone https://github.com/eistiakahmed/coding-brain.git ~/.gemini/antigravity/scratch/coding-brain
ln -sfn ~/.gemini/antigravity/scratch/coding-brain ~/.gemini/config/plugins/coding-brain
```

Antigravity discovers the plugin automatically on the next turn.

## Quick CLI Usage (Memory Store)

```bash
# Save a decision
python3 scripts/memory_store.py add \
  --kind decision \
  --title "Use atomic temp-file writes for memory store" \
  --summary "Prevents partial JSON corruption on interrupted runs." \
  --tags storage,reliability

# Query memory
python3 scripts/memory_store.py query --q "atomic" --limit 5
```

## Running Tests

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```
