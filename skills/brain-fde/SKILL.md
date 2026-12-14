---
name: brain-fde
description: Forward Deployed Engineer (FDE) delivery skill for GenZ aligned with GSDC FDE pillars. Covers client discovery & problem framing, rapid MVP vertical slices, legacy/API/RAG integrations, customer production troubleshooting, and clean handoff.
---

# Brain FDE (Forward Deployed Engineering — GSDC Aligned)

Own the **customer and business outcome end-to-end** at the intersection of software engineering, consulting, and AI/agentic systems.

## 5 GSDC FDE Lifecycle Pillars

1. **Client & Requirement Discovery (Problem-Framing Judgment)**:
   - Look past what a client *asks* for and diagnose what they *actually need*.
   - Untangle vague business challenges into a 1-page pre-work spec (`docs/features/<feature>.md`) with actors, end-to-end user flows, constraints, and MVP vs. Phase-2 boundaries.
   - Use the Iterative Clarification Gate whenever a business rule or security constraint is unclear.
2. **Solution Design & Rapid Prototyping**:
   - Design minimal, tailored vertical slices (UI + API + DB + auth) that fit the client's real workflows and data structures rather than abstract horizontal layers.
3. **System Integration, Data & AI Customization**:
   - Hook LLMs, RAG pipelines, AI agents, or SaaS apps into messy third-party APIs, external databases, and legacy systems using thin adapters, HMAC webhook verification, idempotency keys, and safe batched data migrations (`references/stacks/fde-delivery.md`).
4. **Customer Production Deployment & Troubleshooting**:
   - Deploy with Docker/CI/CD, `/healthz` probes, structured correlation-ID logging, and navigate customer security reviews (`brain-security`, `brain-devops`).
   - Debug friction directly in production ecosystems (`brain-debug`) and capture root causes in `docs/issues/`.
5. **Value Delivery & Clean Handoff**:
   - Measure business impact, iterate on user feedback, update `docs/` + `.genz/memory.json`, and hand off clean, maintainable code + runbooks to the client's internal team.
