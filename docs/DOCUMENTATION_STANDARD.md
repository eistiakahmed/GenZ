# GenZ Engineering Documentation & Legacy Standard

> **Core Principle:** AI hallucinates when context is missing or stale. Maintaining accurate living documentation **before** and **after** every task keeps every future agent session grounded in truth.

---

## 1. Mandatory Documentation Lifecycle

Every non-trivial task, bugfix, or legacy refactor follows a strict **Read → Write Pre-Spec → Execute → Update Post-Doc** cycle:

| Phase | Required Action | Target Location |
| :--- | :--- | :--- |
| **1. Before Planning** | Read existing specs, architecture docs, and legacy notes for the touched modules. | `docs/features/`, `docs/legacy/`, `docs/issues/`, `.genz/memory.json` |
| **2. Before Coding** | Create or update the feature spec, issue analysis, or legacy audit **before** writing code. | `docs/features/<feature>.md`, `docs/issues/<id>.md`, or `docs/legacy/<module>.md` |
| **3. After Execution** | Update the doc with final file paths, schema/API changes, tradeoffs, and exact test results. | Same doc + `scripts/memory_store.py add` |

---

## 2. Feature & System Spec Template (`docs/features/<feature>.md`)

```markdown
# <Feature Name> — Specification

## 1. Business Goal & Client Requirements
- Problem statement and target actors/roles
- End-to-end user flow (entry -> branches -> completion -> failure recovery)
- MVP scope vs. future phases

## 2. Architecture & Contracts
- Files to create/modify
- Data models / DB schema (keys, indices, timestamps)
- API / CLI contracts and error boundaries

## 3. Scalability & Future Impact
- Expected bottlenecks, caching/async strategy, and backward compatibility

## 4. Verification & Post-Implementation Notes
- Exact test commands run and observed results
- Any deviations or follow-up items
```

---

## 3. Issue / Bug Investigation Template (`docs/issues/<issue>.md`)

```markdown
# Issue: <Short Title>

- **Observed Symptom**: Exact error message or failing behavior
- **Root Cause**: File, line, and underlying reason
- **Affected Callers / Blast Radius**: Discovered via `gitnexus impact` or `rg`
- **Fix & Regression Test**: What changed and which test prevents recurrence
- **Future Prevention**: Rule, hook, or architectural guard added
```

---

## 4. Legacy Code Audit Template (`docs/legacy/<module>.md`)

Whenever legacy code is discovered:
1. **Do not blindly rewrite or delete** without mapping callers first.
2. Document in `docs/legacy/<module>.md`:
   - **Current Behavior & Constraints**: What the legacy code does and why it exists.
   - **Callers & Dependencies**: Every file/service relying on it.
   - **Technical Debt & Risks**: Known bugs, security gaps, or performance limits.
   - **Migration / Deprecation Plan**: Safe incremental steps and backward-compatible fallbacks.

---

## 5. Per-Project Persistent Context & Daily Progress Docs

To prevent repeated full-repository rescans (saving quota) and protect production business logic across sessions, every project can be initialized with `npx -y @eistiakahmed/genz init` and maintained via `skills/brain-project-sync/SKILL.md`:

### `docs/PROJECT_CONTEXT.md` (Living Business & Architecture Truth)
```markdown
# Project Context

## 1. Confirmed Business Logic & Domain Rules
- Actors, permissions, core workflows, pricing/state transitions confirmed by the developer

## 2. Production Invariants (Do Not Break)
- Live endpoints, DB contracts, webhooks, external SLAs

## 3. Architecture & File Map
- Key entrypoints, services, schemas, tests (so agents open only relevant files)

## 4. Active Rules & Subagent Focus
- Project constraints, coding conventions, companion plugins used here
```

### `docs/PROGRESS.md` (Daily Tracking & Shift Handoff)
```markdown
# Project Progress

Last Updated: YYYY-MM-DD

## Completed Today
- [x] Finished item (files + verification command)

## In Progress
- [ ] Active item and exact current step

## Remaining / Next Session
- [ ] Queued item for tomorrow

## Incoming / Backlog
- [ ] New client or developer tasks logged mid-day

## Key Decisions
- Approved Option A/B rationale and constraints
```

---

## 6. 10-Subagent Documentation Responsibilities

| Subagent | Documentation Duty |
| :--- | :--- |
| `brain-business-analyst` | Captures client requirements, actors, user flows, and MVP scope. |
| `brain-architect` | Documents system design, blast radius, contracts, and tradeoffs. |
| `brain-designer` | Documents design tokens, UI states, and Figma-to-code decisions. |
| `brain-db-engineer` | Documents schemas, indices, migrations, and rollback notes. |
| `brain-implementer` | Keeps inline docstrings accurate and updates changed file paths. |
| `brain-qa-tester` | Records exact test commands and observed pass/fail evidence. |
| `brain-security` | Documents trust boundaries, threat mitigations, and audit verdicts. |
| `brain-devops` | Documents env vars, CI/CD pipelines, `/healthz`, and runbooks. |
| `brain-performance` | Records baseline vs. optimized benchmarks and caching rules. |
| `brain-reviewer` | Verifies docs match the final diff before approving completion. |
