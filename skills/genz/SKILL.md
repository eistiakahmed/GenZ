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
3. **PLAN_AND_APPROVE (Strict 3-Step Safety Barrier)**:
   - Follow `skills/brain-safety-plan/SKILL.md` strictly: **Step 1** Full Codebase & Dependency Audit → **Step 2** System Impact & Regression Risk Report (Architecture Context, Touched Surfaces, Breaking Risk Assessment, Preservation Guarantee) → **Step 3** Step-by-Step Implementation Plan.
   - **Iterative Clarification**: If any requirement, business flow, or edge case is unclear, keep asking targeted clarifying questions until 100% understood—never guess.
   - Dispatch a read-only `Brain Architect` subagent (`TypeName: "research"` with `agents/brain-architect.md` role) if deep multi-file research is needed.
   - **PAUSE & WAIT**: Do NOT edit application code until the user confirms with "Proceed", "Approved", or revision feedback.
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

| Domain | Built-In GenZ Skill & Optional Companions |
| :--- | :--- |
| **Mentor / Teaching / Tradeoffs** | `skills/brain-mentor/SKILL.md` |
| **Workflow & Milestone Planning** | `skills/genz/SKILL.md`, plus optional `gsd-core`, `superpowers`, `gstack` |
| **System Design & Business Solutions** | `skills/brain-architect-system/SKILL.md`, `references/stacks/devops-saas.md`, `notion` (if connected) |
| **FDE Rapid Client Delivery (GSDC)** | `skills/brain-fde/SKILL.md`, `references/stacks/fde-delivery.md` |
| **Frontend & Figma-to-UI Craft** | `skills/brain-design/SKILL.md`, plus optional `uizze`, `unslop`, `impeccable`, `ui-ux-pro-max`, `shadcn-ui`, `interfaces-dev` |
| **Backend & APIs** | `skills/brain-backend/SKILL.md`, plus optional `ecc-fullstack-kit` (`api-design`, `backend-patterns`, `hexagonal-architecture`) |
| **SQL & Database Engineering** | `skills/brain-sql/SKILL.md`, plus optional `postgres-patterns`, `prisma-patterns`, `database-migrations` |
| **Codebase Graph & Impact** | `gitnexus` (`gitnexus-exploring`, `gitnexus-impact-analysis`, `gitnexus-debugging`, `gitnexus-taint-analysis`) or `rg` fallback |
| **MERN / Next.js / TypeScript** | `skills/brain-fullstack/SKILL.md`, `references/stacks/mern-nextjs.md` |
| **Python / FastAPI / AI & LLM** | `skills/brain-fullstack/SKILL.md`, `references/stacks/python-ai.md` |
| **Laravel, .NET & Rust** | `skills/brain-fullstack/SKILL.md`, `references/stacks/laravel-dotnet-rust.md` |
| **Mobile (Flutter / React Native / Swift)** | `skills/brain-fullstack/SKILL.md`, `references/stacks/flutter-mobile.md` |
| **DevOps, Cloud & SaaS** | `skills/brain-devops/SKILL.md`, `references/stacks/devops-saas.md` |
| **Security & Compliance** | `skills/brain-security/SKILL.md`, plus optional `security-audit`, `gstack` (`cso`) |
| **Debugging, TDD & Code Review** | `skills/brain-debug/SKILL.md`, plus optional `ponytail`, `systematic-debugging`, `webapp-testing` |
| **Testing, E2E & Load QA** | `skills/brain-testing/SKILL.md`, plus optional `webapp-testing`, `playwright-cli`, `gstack` (`qa`) |
| **Performance & Observability** | `skills/brain-performance/SKILL.md`, plus optional `chrome-devtools-plugin` (`debug-optimize-lcp`, `memory-leak-debugging`) |
| **AI, LLM & RAG Engineering** | `skills/brain-ai/SKILL.md`, `references/stacks/python-ai.md` |
| **Git, Worktrees & Releases** | `skills/brain-git/SKILL.md`, plus optional `superpowers` (`using-git-worktrees`, `finishing-a-development-branch`) |
| **Docs Crawler & Auto-Skill Maker** | `skills/brain-skill-maker/SKILL.md`, `scripts/doc_crawler.py` |
| **SEO & Growth** | `claude-seo` (`seo-audit`, `seo-technical`, `seo-schema`, `seo-geo`, `seo-page`) |
| **GCP Data & Analytics** | `data-agent-kit-plugin` (`bigquery-*`, `gcp-dataflow`, `gcp-spark`, `dbt-bigquery`, `google-cloud-storage-*`) |
| **Reverse Engineering & Docs** | `rea` (`reverse-engineer-anything`), `notion`, `google-antigravity-sdk`, `google-developer-knowledge` |
| **Multi-Agent & Automation** | Built-in `run-workflow`, `native_swarm`, `automation`, `mcp-app-development`, `agy-customizations`, `plugin` |
