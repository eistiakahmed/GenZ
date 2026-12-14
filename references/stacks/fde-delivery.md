# FDE (Forward Deployed Engineer / FDSE) Delivery Playbook

- **Embedded Discovery First**: Run `brain-interview` with client operators/engineers and freeze confirmed rules in `docs/PROJECT_CONTEXT.md` before writing integration code.
- **Vertical Slicing**: Prioritize a working end-to-end flow (auth → core action → persistence → UI state) over building abstract horizontal layers first.
- **Core Product vs. Custom Adapter Boundary**: Keep client-specific schemas, field mappings, and vendor quirks isolated inside thin adapter modules/config so core product code stays reusable and upgradeable.
- **Messy Third-Party Integrations**:
  - Verify webhook signatures (HMAC/timestamp), enforce **idempotency keys** on retries, and set explicit HTTP timeouts + exponential backoff.
  - Isolate retries and dead-letter handling cleanly so external outages never corrupt internal state.
- **Dirty Data Migrations**:
  - Validate and quarantine malformed rows instead of crashing mid-batch; run dry-run counts before mutating production tables; keep migrations idempotent.
- **Post-Deploy Ownership & Time-Boxed Roll-Off**:
  - Log correlation IDs on failures, monitor `/healthz`, keep `docs/PROGRESS.md` + runbooks current, verify `./scripts/gate.sh`, and record incidents in `docs/issues/` + `.genz/memory.json` so internal customer teams can take over cleanly.
