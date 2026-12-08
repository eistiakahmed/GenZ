# DevOps, Cloud & SaaS Operations Playbook

- **Containers**: Multi-stage `Dockerfile`s, minimal Alpine/Distroless runtime images, non-root `USER`, and `.dockerignore` excluding secrets/build artifacts.
- **Environment & Secrets**: Validate required env vars at startup; never commit `.env` or hardcoded keys.
- **CI/CD & Rollouts**: Run lint + typecheck + tests + security scan before deploy; expose `/healthz` and `/readyz` for zero-downtime rolling updates.
- **Documentation & Runbooks**: Sync architecture decisions and incident runbooks with `docs/features/` (and Notion via `notion` skill when connected).
