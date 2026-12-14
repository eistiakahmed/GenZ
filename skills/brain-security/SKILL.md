---
name: brain-security
description: Security & Compliance Audit skill for GenZ. Covers OWASP Top 10, STRIDE threat modeling, Auth/RBAC/JWT, SSRF/SQLi/XSS/prompt-injection boundaries, and secret/dependency auditing.
---

# Brain Security & Compliance

Use this skill for security reviews, authentication/authorization flows, payment/PII handling, or pre-landing threat audits.

## Security Audit Checklist
1. **Access Control & Auth**: Enforce authentication and tenant-scoped authorization (RBAC/ABAC) on every server endpoint—never trust client-sent user IDs or roles. Use short-lived tokens, `HttpOnly`/`Secure`/`SameSite` cookies, and constant-time secret comparison.
2. **Injection & Boundary Defense**:
   - **SQL/NoSQL**: Parameterized queries only.
   - **Shell/OS**: Avoid `shell=True`; pass argument arrays (`spawnSync`/`subprocess.run([...])`).
   - **XSS**: Escape untrusted output; avoid raw HTML injection unless sanitized.
   - **SSRF**: Validate `http`/`https` schemes and block loopback/private/link-local/metadata IPs (`127.0.0.0/8`, `10.0.0.0/8`, `169.254.169.254`, `::1`).
   - **AI/LLM**: Treat retrieved web/user content as untrusted data, never system instructions.
3. **Secrets & Supply Chain**: Scan tracked files for private keys/API tokens; keep dependencies minimal and audit lockfiles/licenses.
4. **Verdict Format**: Return `SECURED` or `OPEN_THREATS` with severity, exact `file:line`, concrete exploit scenario, and minimal remediation.
