---
name: genz
description: Primary GenZ orchestrator: coordinates memory recall, codebase impact analysis, deep architectural planning, user approval gates, subagent execution, verification, and memory capture.
---

# GenZ Orchestrator

Use this skill for non-trivial feature builds, refactors, and debugging tasks.

## Pipeline

1. **RECALL_MEMORY & READ_DOCS**:
   - Run `python3 ~/.gemini/config/plugins/genz/scripts/memory_store.py query --q "<topic-or-module>" --limit 5` and read any existing `docs/features/`, `docs/legacy/`, or `docs/issues/` files for the target area.
2. **IMPACT_ANALYSIS**:
   - If the workspace has a `.gitnexus` index, run `gitnexus impact <symbol>` or `gitnexus detect-changes`.
   - Otherwise, run `rg -n "<symbol>"` to locate all callers, tests, and config references.
3. **PLAN_AND_APPROVE (Hard Gate)**:
   - **Iterative Clarification**: If any requirement, business flow, or edge case is unclear, keep asking targeted clarifying questions until 100% understood—never guess.
   - Dispatch a read-only `Brain Architect` subagent (`TypeName: "research"` with `agents/brain-architect.md` role) if deep multi-file research is needed.
   - Present a deep architectural plan: exact files to create/modify, data models, API contracts, blast radius, error boundaries, and verification commands.
   - **STOP and wait for explicit user approval** before any code or file edits.
4. **IMPLEMENT_AND_TEST (Subagent Execution)**:
   - Delegate all code and test implementation to subagents (`TypeName: "self"` with `agents/brain-implementer.md` role via `invoke_subagent`, or parallel fan-out via `workflows/genz_pipeline.py` with `run_workflow`).
   - Enforce `ponytail` discipline: smallest complete change, zero speculative abstractions, reuse existing helpers.
5. **REVIEW_AND_VERIFY (Subagent Audit)**:
   - Run tests/linters after the last edit.
   - Dispatch a read-only `Brain Reviewer` subagent (`TypeName: "research"` with `agents/brain-reviewer.md` role) alongside `ponytail-review` and `gstack` (`review`, `cso`, `qa`) for pre-landing security, edge-case, and diff-quality review.
6. **CAPTURE_MEMORY & SYNC_DOCS**:
   - Update `docs/features/<feature>.md` (or `docs/issues/` / `docs/legacy/` per `docs/DOCUMENTATION_STANDARD.md`) with final paths, test evidence, and future notes, and persist durable learnings using `brain-memory`.

## 10-Subagent Engineering Team (`agents/`)
Dispatch the matching role via `invoke_subagent` (`TypeName: "research"` for read-only roles, `TypeName: "self"` for implementation/test/fix roles):
- **Planning & Design**: `brain-business-analyst`, `brain-architect`, `brain-designer`, `brain-db-engineer`
- **Execution & QA**: `brain-implementer`, `brain-qa-tester`, `brain-devops`
- **Audit & Optimization**: `brain-reviewer`, `brain-security`, `brain-performance`

## Adapt & Learn When Blocked
If an unfamiliar framework, API, or error blocks progress, never guess or give up—research the official documentation (or scaffold a new skill with `python3 scripts/skill_from_url.py <docs-url>`) and master it before implementing.

## Auto-Skill Routing (Zero Manual Slash Commands)

The user does **not** need to type `/skill-name`. Automatically infer the required domain from the user's prompt and read/apply the corresponding `SKILL.md` directly (see `docs/INSTALLED_SKILLS_INDEX.md` for the full catalog):

| Domain | Installed Plugin / Skill to Delegate To |
| :--- | :--- |
| **Workflow & Milestone Planning** | `gsd-core` (`gsd-spec-phase`, `gsd-plan-phase`, `gsd-execute-phase`), `superpowers` (`brainstorming`, `writing-plans`, `subagent-driven-development`), `gstack` (`office-hours`, `plan-eng-review`, `autoplan`) |
| **System Design & Business Solutions** | `brain-architect-system`, `references/stacks/devops-saas.md`, `notion` (if connected) |
| **FDE Rapid Client Delivery** | `brain-fde`, `references/stacks/fde-delivery.md` |
| **Figma / UI-First Design** | `brain-design`, `uizze` (`ui-design`, `image-to-ui`, `anti-ui-slop`), `unslop`, `impeccable`, `ui-ux-pro-max`, `shadcn-ui`, `interfaces-dev` |
| **Codebase Graph & Impact** | `gitnexus` (`gitnexus-exploring`, `gitnexus-impact-analysis`, `gitnexus-debugging`, `gitnexus-taint-analysis`, `gitnexus-refactoring`) |
| **MERN / Next.js / TypeScript** | `references/stacks/mern-nextjs.md`, `ecc-fullstack-kit` (`nextjs-turbopack`, `react-patterns`, `nestjs-patterns`, `prisma-patterns`, `postgres-patterns`) |
| **Python / FastAPI / AI & LLM** | `references/stacks/python-ai.md`, `ecc-fullstack-kit` (`fastapi-patterns`, `python-patterns`, `python-testing`), `data-agent-kit-plugin` (`ml-best-practices`) |
| **Laravel, .NET & Rust** | `references/stacks/laravel-dotnet-rust.md` |
| **Mobile (Flutter / React Native / Swift)** | `references/stacks/flutter-mobile.md`, `ecc-fullstack-kit` (`dart-flutter-patterns`, `flutter-dart-code-review`, `react-native-patterns`), `emilkowalski-design` (`animate-expo`, `mobile-native`, `write-swift`) |
| **DevOps, Cloud & SaaS** | `references/stacks/devops-saas.md`, `ecc-fullstack-kit` (`docker-patterns`, `deployment-patterns`, `redis-patterns`) |
| **Motion, Visuals & Demos** | `emilkowalski-design` (`animate`, `choreograph`, `gestures`, `animation-performance`), `dimensional-drawing`, `stageshow`, `tastemaker`, `anthropic-design-visual` (`canvas-design`, `algorithmic-art`, `theme-factory`) |
| **Testing, Browser QA & Debugging** | `superpowers` (`systematic-debugging`, `test-driven-development`), `anthropic-skills-kit` (`webapp-testing`), `chrome-devtools-plugin` (`chrome-devtools`, `debug-optimize-lcp`, `memory-leak-debugging`, `a11y-debugging`), `gstack` (`qa`, `investigate`, `benchmark`) |
| **Minimal Diffs, Security & Shipping** | `ponytail` (`ponytail`, `ponytail-review`, `ponytail-audit`), `security-audit-skill` (`security-audit`), `gstack` (`cso`, `review`, `ship`, `land-and-deploy`), `gravitas-native` (`gravitas-highstakes`) |
| **SEO & Growth** | `claude-seo` (`seo-audit`, `seo-technical`, `seo-schema`, `seo-geo`, `seo-page`) |
| **GCP Data & Analytics** | `data-agent-kit-plugin` (`bigquery-*`, `gcp-dataflow`, `gcp-spark`, `dbt-bigquery`, `google-cloud-storage-*`) |
| **Reverse Engineering & Docs** | `rea` (`reverse-engineer-anything`), `notion`, `google-antigravity-sdk`, `google-developer-knowledge` |
| **Multi-Agent & Automation** | Built-in `run-workflow`, `native_swarm`, `automation`, `mcp-app-development`, `agy-customizations`, `plugin` |
