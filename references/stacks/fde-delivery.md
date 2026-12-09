# FDE (Forward Deployed Engineer) Delivery Playbook

- **Vertical Slicing**: Prioritize a working end-to-end flow (auth → core action → persistence → UI state) over building abstract horizontal layers first.
- **Messy Third-Party Integrations**:
  - Verify webhook signatures (HMAC/timestamp), enforce **idempotency keys** on retries, and set explicit HTTP timeouts + exponential backoff.
  - Wrap external APIs behind a thin adapter so vendor quirks never leak into core domain logic.
- **Dirty Data Migrations**:
  - Validate and quarantine malformed rows instead of crashing mid-batch; run dry-run counts before mutating production tables; keep migrations idempotent.
- **Post-Deploy Ownership**:
  - Log correlation IDs on failures, monitor `/healthz`, and capture every production incident root cause in `docs/issues/` and `.genz/memory.json`.
