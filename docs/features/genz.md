# GenZ v2.1 — Feature Specification

## 1. Overview

`GenZ v2.1` is a self-contained, cross-agent engineering brain for **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**. It ships **20 built-in production skills**, **10 specialized subagent roles**, **6 progressive-disclosure stack playbooks**, an **Always-On Auto-Router + Principal Engineer/Teacher persona**, **interactive business-logic interviewing**, **per-project persistent context and daily progress tracking**, **deterministic lifecycle hooks & quality gates**, **SQLite FTS5 persistent memory**, and a **Multi-Page Documentation Crawler & Auto-Skill Maker**.

---

## 2. State Machine

```text
[PROJECT_CONTEXT & MEMORY] -> [INTERVIEW_BUSINESS_LOGIC] -> [IMPACT_ANALYSIS] -> [PRE_WORK_DOC & DEEP_PLAN] -> [USER_APPROVAL] -> [TRIAGE_BUILD & TEST] -> [GATE_AND_REVIEW] -> [PROGRESS_SYNC & MEMORY]
```

| State | Responsibility | Primary Tool / Asset |
| :--- | :--- | :--- |
| `PROJECT_CONTEXT & MEMORY` | Read `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, `docs/`, and query `.genz/memory.json` (SQLite FTS5) first to avoid full-repo rescans | `skills/brain-project-sync/SKILL.md`, `scripts/memory_store.py query` |
| `INTERVIEW_BUSINESS_LOGIC` | Ask structured discovery questions and share Option A/B recommendations before planning; never invent business logic | `skills/brain-interview/SKILL.md`, `rules/AGENTS.md` |
| `IMPACT_ANALYSIS` | Map callers, dependents, and blast radius before editing | `gitnexus impact` or `rg` |
| `PRE_WORK_DOC & DEEP_PLAN` | Write/update `docs/features/`, `docs/issues/`, or `docs/legacy/` **before coding** and present architectural plan + tradeoffs | `docs/DOCUMENTATION_STANDARD.md`, `skills/brain-safety-plan/SKILL.md`, `brain-mentor` |
| `USER_APPROVAL` | Hard stop until explicit user approval | `rules/AGENTS.md` |
| `TRIAGE_BUILD & TEST` | Execute minor fixes inline; delegate heavy/parallel slices to subagents with minimal diffs | `agents/brain-*.md`, `workflows/genz_pipeline.py` |
| `GATE_AND_REVIEW` | Run `./scripts/gate.sh` + security/diff review | `scripts/gate.sh`, `brain-security`, `brain-reviewer` |
| `PROGRESS_SYNC & MEMORY` | Sync `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, feature docs, and save durable learnings | `skills/brain-project-sync/SKILL.md`, `scripts/memory_store.py add` |

---

## 3. Built-In Skills (20 Self-Contained Skills)

1. `genz` — Master orchestrator & 10-subagent team coordinator
2. `brain-mentor` — Principal Engineer & Teacher Mode (explains *why*, compares tradeoffs, teaches concepts, challenges bad assumptions)
3. `brain-fde` — GSDC Forward Deployed Engineer (Discovery, Prototyping, Legacy/API/RAG Integration, Production Troubleshooting, Value Delivery & Handoff)
4. `brain-architect-system` — System Design, Scalability & Business Solutions (Capacity, Load Balancing, Caching, Sharding, Queues, Multi-Tenancy, SDLC)
5. `brain-design` — Frontend & UI/UX Craft (Figma-to-Code, Tokens, WCAG 2.2 Accessibility, Motion, Anti-Slop, Real UI States)
6. `brain-backend` — Backend & API Engineering (REST/GraphQL/gRPC, Clean/Hexagonal Architecture, Validation, Caching, Queues)
7. `brain-sql` — Database & SQL Engineering (1NF–3NF, Indexing B-Tree/GIN/BRIN, `EXPLAIN ANALYZE`, ACID/Locking, Zero-Downtime Migrations, N+1 Elimination)
8. `brain-fullstack` — Full-Stack Vertical Slices (MERN/Next.js, Python/FastAPI/AI, Flutter, Laravel/.NET/Rust)
9. `brain-devops` — DevOps, Cloud & SRE (Multi-Stage Docker, CI/CD, Nginx, `/healthz`, Observability, Zero-Downtime Rollouts)
10. `brain-security` — Security & Compliance (OWASP Top 10, STRIDE, Auth/RBAC/JWT, SSRF/SQLi/XSS/Prompt-Injection Boundaries, Secrets Audit)
11. `brain-debug` — Systematic Debugging, TDD & Code Review (Reproduce → Root Cause → Failing Test → Minimal Fix → Verify)
12. `brain-memory` — Persistent SQLite FTS5 Memory
13. `brain-skill-maker` — Multi-Page Docs Crawler & Auto-Skill Maker
14. `brain-safety-plan` — Strict 3-Step Pre-Implementation Codebase Audit, Regression Risk Report & Non-Breaking Plan Barrier (PAUSE & WAIT for "Proceed" / "Approved")
15. `brain-testing` — Unit, Integration, API Contract, Playwright E2E, Load Testing & Flaky-Test Prevention
16. `brain-performance` — Core Web Vitals (LCP/CLS/INP), React/Next.js Profiling, p95/p99 Latency Budgets, OpenTelemetry & Memory-Leak Debugging
17. `brain-ai` — AI/LLM & RAG Engineering (Chunking, Hybrid Retrieval, Structured Tool-Calling, Evals, Cost/Latency Routing & Prompt-Injection Guardrails)
18. `brain-git` — Git Worktrees, Atomic Conventional Commits, Safe Reverts/Rollbacks, PR Checklists & Semantic Releases
19. `brain-interview` — Interactive business-logic questionnaire & senior recommendation gate (zero self-invented logic)
20. `brain-project-sync` — Persistent per-project `docs/PROJECT_CONTEXT.md` + `docs/PROGRESS.md` daily tracking so agents skip full-repo rescans

---

## 4. Multi-Page Docs Crawler & Project Init (`scripts/doc_crawler.py`, `bin/cli.mjs`)

- **Crawl CLI Contract**: `npx -y @eistiakahmed/genz crawl <url> [--name <slug>] [--max-pages 10] [--max-depth 2] [--out-dir .] [--sitemap] [--register]`
- **Init CLI Contract**: `npx -y @eistiakahmed/genz init [dir] [--force]` — scaffolds `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, and `.genz/RULES.md` inside any project without overwriting existing files unless `--force` is passed.
- **SSRF Protection**: Only `http://` / `https://` URLs; resolves DNS and blocks loopback, private, link-local, and reserved IPs on every crawled URL.
- **Discovery**: Supports optional `/sitemap.xml` seeding (`--sitemap`) and same-origin HTML `<a href>` BFS crawling up to `--max-pages` and `--max-depth`.
- **Auto-Registration (`--register`)**: Appends the newly created skill entry to `skills/genz/SKILL.md` so the auto-router discovers it immediately.

---

## 5. Memory Store & Error Boundaries

- **Locations**: `<cwd>/.genz/memory.json` (project) or `~/.genz/memory.json` (global), with legacy `.coding-brain/memory.json` read fallback.
- **Safety**: Exclusive advisory lock (`fcntl.flock` on POSIX, `msvcrt.locking` on Windows), atomic temp-file + `os.fsync()` + `os.replace()`, paired with SQLite FTS5 (`memory.db`) BM25 search.
- **Always-On Auto-Router**: Compact intent → built-in skill path table embedded directly in `rules/AGENTS.md`, `AGENTS.md`, `CLAUDE.md`, and `.cursor/rules/genz.mdc`.

---

## 6. Task-Size Triage & 7-Companion Synergy

### Task-Size Triage (Quota & Speed Optimization)
- **Quick Tasks** (pure questions, single-file tweaks, 1–2 line fixes): Execute inline directly—skip subagent spawning and pre-work doc ceremony to avoid wasting quota.
- **Heavy / Risky Tasks** (multi-file features, refactors, DB migrations, auth/security changes): Enforce the full `brain-safety-plan` 3-step audit, pre-work `docs/` spec, explicit user approval, and parallel subagents (`agents/brain-*.md`) only when slices are independent.

### 7+ Companion Precedence Contract
When installed alongside `GenZ`, responsibilities are cleanly partitioned so workflows never collide:
- **`GenZ`**: Master interview & plan gate, `docs/PROJECT_CONTEXT.md` + `docs/PROGRESS.md`, `docs/` specs, `.genz/memory.json`, `./scripts/gate.sh`.
- **`ponytail`**: Minimal-diff discipline and `ponytail-review`.
- **`superpowers`**: `systematic-debugging`, `test-driven-development`, and `using-git-worktrees`.
- **`ecc-fullstack-kit`**: Deep stack patterns (MERN, Python, Flutter, Postgres/Prisma/Redis, Docker).
- **`gstack`**: Pre-landing `/review`, `/cso`, browser `/qa`, `/investigate`, and `/ship`.
- **`impeccable`**: High-craft visual UI direction and finish polish alongside `brain-design`.
- **`security-audit-skill`**: 6-phase adversarial security auditing.
- **`gsd-core`**: Multi-milestone roadmaps (`ROADMAP.md`, `gsd-plan-phase`, `gsd-execute-phase`).
- **`rea`**: Reverse engineering web/Electron apps, bundles, and undocumented APIs.
