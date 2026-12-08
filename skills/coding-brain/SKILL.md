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
3. **PLAN_AND_APPROVE (Hard Gate)**:
   - Dispatch a read-only `Brain Architect` subagent (`TypeName: "research"` with `agents/brain-architect.md` role) if deep multi-file research is needed.
   - Present a deep architectural plan: exact files to create/modify, data models, API contracts, blast radius, error boundaries, and verification commands.
   - **STOP and wait for explicit user approval** before any code or file edits.
4. **IMPLEMENT_AND_TEST (Subagent Execution)**:
   - Delegate all code and test implementation to subagents (`TypeName: "self"` with `agents/brain-implementer.md` role via `invoke_subagent`, or parallel fan-out via `workflows/coding_brain_pipeline.py` with `run_workflow`).
   - Enforce `ponytail` discipline: smallest complete change, zero speculative abstractions, reuse existing helpers.
5. **REVIEW_AND_VERIFY (Subagent Audit)**:
   - Run tests/linters after the last edit.
   - Dispatch a read-only `Brain Reviewer` subagent (`TypeName: "research"` with `agents/brain-reviewer.md` role) alongside `ponytail-review` and `gstack` (`review`, `cso`, `qa`) for pre-landing security, edge-case, and diff-quality review.
6. **CAPTURE_MEMORY**:
   - Persist durable decisions or non-obvious root causes using `brain-memory`.

## Auto-Skill Routing (Zero Manual Slash Commands)

The user does **not** need to type `/skill-name`. Automatically infer the required domain from the user's prompt and read/apply the corresponding `SKILL.md` directly (see `docs/INSTALLED_SKILLS_INDEX.md` for the full catalog):

| Domain | Installed Plugin / Skill to Delegate To |
| :--- | :--- |
| **Workflow & Milestone Planning** | `gsd-core` (`gsd-spec-phase`, `gsd-plan-phase`, `gsd-execute-phase`), `superpowers` (`brainstorming`, `writing-plans`, `subagent-driven-development`), `gstack` (`office-hours`, `plan-eng-review`, `autoplan`) |
| **Codebase Graph & Impact** | `gitnexus` (`gitnexus-exploring`, `gitnexus-impact-analysis`, `gitnexus-debugging`, `gitnexus-taint-analysis`, `gitnexus-refactoring`) |
| **Backend, APIs, DB & DevOps** | `ecc-fullstack-kit` (`api-design`, `backend-patterns`, `fastapi-patterns`, `nestjs-patterns`, `nextjs-turbopack`, `postgres-patterns`, `prisma-patterns`, `redis-patterns`, `hexagonal-architecture`, `docker-patterns`, `deployment-patterns`) |
| **Mobile (Flutter / React Native / Swift)** | `ecc-fullstack-kit` (`dart-flutter-patterns`, `flutter-dart-code-review`, `react-native-patterns`), `emilkowalski-design` (`animate-expo`, `mobile-native`, `write-swift`) |
| **UI/UX Craft & Anti-Slop** | `uizze` (`ui-design`, `image-to-ui`, `anti-ui-slop`), `unslop`, `taste-skill` (`design-taste-frontend`), `oil-ui`, `interfaces-dev` (`better-layout`, `better-accessibility`, `better-colors`, `better-typography`, `better-ui`), `shadcn-ui`, `ui-ux-pro-max`, `designer-skills` |
| **Motion, Visuals & Demos** | `emilkowalski-design` (`animate`, `choreograph`, `gestures`, `animation-performance`), `dimensional-drawing`, `stageshow`, `tastemaker`, `anthropic-design-visual` (`canvas-design`, `algorithmic-art`, `theme-factory`) |
| **Testing, Browser QA & Debugging** | `superpowers` (`systematic-debugging`, `test-driven-development`), `anthropic-skills-kit` (`webapp-testing`), `chrome-devtools-plugin` (`chrome-devtools`, `debug-optimize-lcp`, `memory-leak-debugging`, `a11y-debugging`), `gstack` (`qa`, `investigate`, `benchmark`) |
| **Minimal Diffs, Security & Shipping** | `ponytail` (`ponytail`, `ponytail-review`, `ponytail-audit`), `security-audit-skill` (`security-audit`), `gstack` (`cso`, `review`, `ship`, `land-and-deploy`), `gravitas-native` (`gravitas-highstakes`) |
| **SEO & Growth** | `claude-seo` (`seo-audit`, `seo-technical`, `seo-schema`, `seo-geo`, `seo-page`) |
| **GCP Data & Analytics** | `data-agent-kit-plugin` (`bigquery-*`, `gcp-dataflow`, `gcp-spark`, `dbt-bigquery`, `google-cloud-storage-*`) |
| **Reverse Engineering & Docs** | `rea` (`reverse-engineer-anything`), `notion`, `google-antigravity-sdk`, `google-developer-knowledge` |
| **Multi-Agent & Automation** | Built-in `run-workflow`, `native_swarm`, `automation`, `mcp-app-development`, `agy-customizations`, `plugin` |
