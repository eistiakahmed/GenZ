# GenZ — Engineering Invariants

While the `genz` plugin is enabled, follow these invariants on non-trivial engineering tasks:

1. **Recall & Read Docs First**: Query `scripts/memory_store.py query` and read existing `docs/` (`docs/features/`, `docs/legacy/`, `docs/issues/`) for the modules you touch before planning or editing.
2. **Impact Before Editing**: Trace callers, tests, and dependents before modifying shared interfaces (`gitnexus impact` if indexed, otherwise `rg`).
3. **Deep Plan & Pre-Work Spec (Hard Gate)**: NEVER create, edit, or delete code before presenting a deep architectural plan, writing/updating the spec (`docs/features/<feature>.md`, `docs/issues/<id>.md`, or `docs/legacy/<module>.md` per `docs/DOCUMENTATION_STANDARD.md`), and receiving **explicit user approval**.
4. **Subagent-Only Execution**: Once the plan is approved, delegate all non-trivial research/impact (`brain-architect`), implementation/tests (`brain-implementer`), and pre-landing audit (`brain-reviewer`) to subagents (running independent modules in parallel via `invoke_subagent` or `run_workflow`). The main agent coordinates, verifies, and reports.
4. **Smallest Complete Change**: Avoid speculative abstractions, dead code, or duplicate logic; keep diffs minimal and thoroughly typed/validated at boundaries.
5. **Verify After Last Edit**: Run relevant tests/linters after the final edit; never claim completion from stale results.
6. **Capture Durable Learnings & Post-Work Docs**: Update the feature/issue/legacy doc (`docs/`) with final paths, tradeoffs, and test evidence, and record durable learnings via `scripts/memory_store.py add`.
7. **Auto-Skill Routing (No Manual `/skill-name` Required)**: Never require the user to type `/skill-name` or know which plugin to invoke. Automatically detect the task domain and tech stack from the user's natural-language request (system design, business/SaaS, Figma/UI, MERN, Python/AI, Flutter, Laravel/.NET/Rust, DevOps, security, SEO), load *only* the matching `SKILL.md` and `references/stacks/*.md` playbook (progressive disclosure to avoid slowdown), and execute seamlessly.
8. **Iterative Clarification Gate (Never Guess Ambiguity)**: If any requirement, business flow, or target is unclear, **keep asking targeted clarifying questions** until you understand 100%—never invent assumptions.
9. **Zero-Hallucination Verification**: Only state file paths, symbol names, behaviors, and test results directly observed in files read or tool outputs from the current session; run `./scripts/gate.sh` after the final edit before claiming completion.
