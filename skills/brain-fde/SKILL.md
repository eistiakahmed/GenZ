---
name: brain-fde
description: Forward Deployed Engineer (FDE) delivery skill for GenZ. Use for rapid client discovery-to-MVP vertical slices, messy third-party integrations, safe data migrations, and post-deploy feedback loops.
---

# Brain FDE (Forward Deployed Engineering)

Own the **customer and business outcome end-to-end**—from messy requirements to live production impact.

## FDE Execution Loop

1. **Discovery-to-Spec (Fast, Zero Guessing)**:
   - Turn raw client notes into a 1-page spec (`docs/features/<feature>.md`) with explicit actors, end-to-end flows, and MVP vs. Phase-2 boundaries.
   - Use the Iterative Clarification Gate whenever a business rule or integration detail is ambiguous.
2. **Vertical Slice Delivery**:
   - Ship working end-to-end slices (UI + API + DB + auth) instead of disconnected layers.
   - Load `references/stacks/fde-delivery.md` for integration, webhook, idempotency, and data-migration guardrails.
3. **Production Feedback Loop**:
   - Verify with `./scripts/gate.sh`, deploy with `/healthz` + structured error logging, and feed real production issues back into `docs/issues/` and `.genz/memory.json`.
