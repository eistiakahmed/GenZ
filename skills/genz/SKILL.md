---
name: genz
description: Primary GenZ orchestrator: coordinates memory recall, codebase impact analysis, deep architectural planning, user approval gates, subagent execution, verification, and memory capture.
---

# GenZ Orchestrator

Use this skill for multi-file features, refactors, debugging, and system design. For quick questions or 1–2 file fixes, use **Task-Size Triage** and execute inline without spawning subagents.

## Pipeline

1. **PROJECT_CONTEXT & RECALL_MEMORY**:
   - Read `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, and `.genz/RULES.md` first (`skills/brain-project-sync/SKILL.md`) so you only open targeted files instead of rescanning the entire codebase.
   - Query `python3 ~/.gemini/config/plugins/genz/scripts/memory_store.py query --q "<topic-or-module>" --limit 5` and read existing `docs/features/`, `docs/legacy/`, or `docs/issues/`.
2. **INTERVIEW_BUSINESS_LOGIC (Zero Self-Invented Logic)**:
   - Run `skills/brain-interview/SKILL.md`: ask 3-5 focused questions about actors, "what happens next?", edge cases, and production safety boundaries; share Option A (Recommended) vs. Option B tradeoffs; get explicit user confirmation before writing any plan or logic.
3. **IMPACT_ANALYSIS**:
   - Run `gitnexus impact <symbol>` if indexed, otherwise `grep -rn "<symbol>"` to trace callers and tests.
4. **PLAN_AND_APPROVE (Strict 3-Step Safety Barrier)**:
   - Follow `skills/brain-safety-plan/SKILL.md` strictly: **Step 1** Audit → **Step 2** Regression Risk Report & Preservation Guarantee → **Step 3** Step-by-Step Plan (and pre-work spec in `docs/`).
   - **PAUSE & WAIT**: Do NOT edit application code until the user confirms with "Proceed", "Approved", or revision feedback.
5. **IMPLEMENT_AND_TEST (Triage: Inline vs. Subagents)**:
   - Execute minor changes inline; for heavy/parallel slices, delegate to subagents (`TypeName: "self"` with `agents/brain-implementer.md`, or `workflows/genz_pipeline.py`) enforcing `ponytail` minimal diffs and `superpowers` TDD/worktrees.
6. **REVIEW_AND_VERIFY**:
   - Run `./scripts/gate.sh` (or tests/linters) after the last edit, and audit via `Brain Reviewer` alongside `ponytail-review`, `gstack` (`/review`, `/cso`, `/qa`), and `security-audit-skill`.
7. **PROGRESS_SYNC & CAPTURE_MEMORY**:
   - Update `docs/PROGRESS.md` (done today, in progress, remaining, incoming), `docs/PROJECT_CONTEXT.md` (if rules changed), feature docs (`docs/DOCUMENTATION_STANDARD.md`), and persist durable learnings via `brain-memory`.

## Companion Precedence
`GenZ` owns the interview gate, `docs/PROJECT_CONTEXT.md` / `docs/PROGRESS.md`, safety barrier, and memory. Delegate minimal diffs to `ponytail`, TDD/debugging/worktrees to `superpowers`, UI craft to `impeccable`, deep stack patterns to `ecc-fullstack-kit`, PR/QA/shipping to `gstack`, 6-phase adversarial security to `security-audit-skill`, multi-milestone roadmaps to `gsd-core`, and reverse engineering to `rea`.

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
| **Business-Logic Interview (Before Coding)** | `skills/brain-interview/SKILL.md` |
| **Per-Project Context & Daily Progress** | `skills/brain-project-sync/SKILL.md` (`docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`) |
| **Pre-Work Safety Audit & Plan Gate** | `skills/brain-safety-plan/SKILL.md` |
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
