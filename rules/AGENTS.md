# Coding Brain — Engineering Invariants

While the `coding-brain` plugin is enabled, follow these invariants on non-trivial engineering tasks:

1. **Recall Before Reinventing**: Check project/global memory (`scripts/memory_store.py query`) for prior architectural decisions or bug root-causes on the modules you touch.
2. **Impact Before Editing**: Trace callers, tests, and dependents before modifying shared interfaces (`gitnexus impact` if indexed, otherwise `rg`).
3. **Deep Plan Before Coding (Hard Gate)**: NEVER create, edit, or delete files before presenting a deep architectural plan (files affected, data models, API contracts, blast radius, error boundaries, and verification commands) and receiving **explicit user approval**.
4. **Subagent-Only Execution**: Once the plan is approved, delegate all non-trivial research/impact (`brain-architect`), implementation/tests (`brain-implementer`), and pre-landing audit (`brain-reviewer`) to subagents (running independent modules in parallel via `invoke_subagent` or `run_workflow`). The main agent coordinates, verifies, and reports.
4. **Smallest Complete Change**: Avoid speculative abstractions, dead code, or duplicate logic; keep diffs minimal and thoroughly typed/validated at boundaries.
5. **Verify After Last Edit**: Run relevant tests/linters after the final edit; never claim completion from stale results.
6. **Capture Durable Learnings**: Record non-obvious bug root causes or architectural decisions with `scripts/memory_store.py add` at task completion.
7. **Auto-Skill Routing (No Manual `/skill-name` Required)**: Never require the user to type `/skill-name` or know which plugin to invoke. Automatically detect the task domain from the user's natural-language request (planning, codebase graph, backend/DB, frontend/UI, motion, debugging/QA, security, SEO, GCP data, reverse engineering), read the matching `SKILL.md` from installed plugins/global skills, and execute it seamlessly.
