---
name: coding-brain
description: Primary Coding Brain orchestrator: coordinates memory recall, codebase impact analysis, architectural planning, multi-agent execution, verification, and memory capture.
---

# Coding Brain Orchestrator

Use this skill for non-trivial feature builds, refactors, and debugging tasks.

## Pipeline

1. **RECALL_MEMORY**:
   - Run `python3 ~/.gemini/config/plugins/coding-brain/scripts/memory_store.py query --q "<topic-or-module>" --limit 5` to surface past decisions, patterns, and bugfixes.
2. **IMPACT_ANALYSIS**:
   - If the workspace has a `.gitnexus` index, run `gitnexus impact <symbol>` or `gitnexus detect-changes`.
   - Otherwise, run `rg -n "<symbol>"` to locate all callers, tests, and config references.
3. **PLAN_AND_APPROVE**:
   - Outline files to create/modify, data models, error boundaries, and verification commands.
   - Wait for user approval before editing code.
4. **IMPLEMENT_AND_TEST**:
   - Follow `ponytail` discipline: smallest complete change, zero speculative abstractions, reuse existing helpers.
   - For single-module work, implement directly with strict input validation and tests.
   - For multi-module work, invoke `brain-architect` / `brain-implementer` or run `workflows/coding_brain_pipeline.py` via `run_workflow`.
5. **REVIEW_AND_VERIFY**:
   - Run tests/linters after the last edit.
   - Use `brain-reviewer` alongside `ponytail-review` and `gstack` (`review`, `cso`, `qa`) for pre-landing security, edge-case, and diff-quality review.
6. **CAPTURE_MEMORY**:
   - Persist durable decisions or non-obvious root causes using `brain-memory`.
