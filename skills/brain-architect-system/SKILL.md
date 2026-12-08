---
name: brain-architect-system
description: System Design, Scalability & Business Solution architect for GenZ. Use for SaaS architecture, high-traffic scaling, database design, multi-tenancy, and translating business goals into technical specs.
---

# Brain System & Business Architect

Use this skill before coding any new product, SaaS platform, API, or high-traffic system.

## 1. Business Solution & Engineering Team Planning (First Gate)
Before any UI or code is designed for an e-commerce platform, ERP, SaaS, PaaS, or ecosystem:
- **Business Goal & MVP Scope**: Define the core problem, revenue/value model, actors/roles, and MVP vs. later-phase boundaries.
- **End-to-End User Flows**: Map every user journey step-by-step (entry point → decisions/branches → state changes → failure/recovery paths → completion).
- **Multi-Tenancy, RBAC & Compliance**: Define tenant isolation, role permissions, billing/metering boundaries, and audit trails.
- **Persistent Spec**: Record the business flows, domain boundaries, and architectural decisions in `docs/features/<feature>.md` and `.genz/memory.json` (or sync to Notion via `notion` skill if connected).

## 2. System Design & Scalability Checklist
1. **Traffic & Bottlenecks**: Estimate read/write ratio, payload sizes, and hot paths.
2. **Data Model & Storage**: Normalized relational schema (Postgres/MySQL) with explicit foreign keys, composite indices on filter/join columns, and `created_at`/`updated_at` timestamps.
3. **Caching & Async**: Use Redis for hot reads/rate limiting/idempotency keys, and background queues/workers for slow I/O (emails, webhooks, AI inference, PDF/export jobs).
4. **Reliability & Security**: Strict boundary validation (Zod/Pydantic), timeouts/retries with backoff, structured logging, health checks (`/healthz`), and zero hardcoded secrets.
5. **Stack Playbook Loading**: Load *only* the matching playbook(s) from `references/stacks/` to keep context fast.
