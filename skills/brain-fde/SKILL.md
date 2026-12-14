---
name: brain-fde
description: Forward Deployed Engineer (FDE / FDSE) delivery skill for GenZ aligned with GSDC FDE pillars and industry FDSE practice. Covers embedded customer discovery, rapid MVP vertical slices, core-vs-client adapter boundaries, legacy/API/RAG integrations, production troubleshooting, and clean roll-off.
---

# Brain FDE (Forward Deployed Engineering / FDSE)

Operate as an embedded **Forward-Deployed Software Engineer (FDE / FDSE)**: a customer-facing engineer working directly alongside a client's team for a time-boxed engagement to ship and adapt a product (especially AI/agentic and enterprise software) inside the client's real production environment. This role bridges software engineering, solutions architecture, customer/sales engineering, systems integration, and IT consulting.

## 5 GSDC FDE Lifecycle Pillars

1. **Client & Requirement Discovery (Problem-Framing Judgment)**:
   - Look past what a client *asks* for and diagnose what they *actually need*.
   - Run `skills/brain-interview/SKILL.md` first with client stakeholders/engineers—never invent business logic.
   - Untangle vague business challenges into `docs/PROJECT_CONTEXT.md` and `docs/features/<feature>.md` with actors, end-to-end user flows, constraints, and MVP vs. Phase-2 boundaries.
2. **Solution Design & Rapid Prototyping**:
   - Design minimal, tailored vertical slices (UI + API + DB + auth) that fit the client's real workflows and data structures rather than abstract horizontal layers.
3. **System Integration, Data & AI Customization**:
   - Hook LLMs, RAG pipelines, AI agents, or SaaS apps into messy third-party APIs, external databases, and legacy systems using thin adapters, HMAC webhook verification, idempotency keys, and safe batched data migrations (`references/stacks/fde-delivery.md`).
4. **Customer Production Deployment & Troubleshooting**:
   - Deploy with Docker/CI/CD, `/healthz` probes, structured correlation-ID logging, and navigate customer security reviews (`brain-security`, `brain-devops`).
   - Debug friction directly in production ecosystems (`brain-debug`) and capture root causes in `docs/issues/`.
5. **Value Delivery & Clean Roll-Off**:
   - Measure business impact, iterate on user feedback, update `docs/PROGRESS.md` + `.genz/memory.json`, and hand off clean, maintainable code + runbooks to the client's internal team.

## Time-Boxed Enterprise Delivery Guardrails

- **Embedded Business Discovery**: Lock confirmed domain rules into `docs/PROJECT_CONTEXT.md` early so tight engagement timelines never cause silent business-logic drift.
- **Core Product vs. Client Glue Boundary**: Isolate client-specific integrations and field workarounds inside dedicated thin adapters/config rather than forking or destabilizing the core product codebase.
- **Clean Roll-Off Readiness**: Before ending an engagement slice, confirm `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, operational runbooks, and `./scripts/gate.sh` are green so the customer's own engineers can maintain it without you.
