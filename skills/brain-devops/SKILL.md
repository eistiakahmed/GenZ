---
name: brain-devops
description: DevOps, Cloud & SRE skill for GenZ. Covers multi-stage Dockerfiles, CI/CD pipelines, Nginx reverse proxy, zero-downtime rollouts, observability, and startup environment validation.
---

# Brain DevOps & SRE

Use this skill for Docker, Kubernetes, CI/CD pipelines, reverse proxies, cloud deployments, and operational reliability.

## Core Standards
1. **Container Craft**: Use multi-stage Dockerfiles with minimal runtime images (`alpine` / `distroless`), pinned base tags, `.dockerignore`, and a dedicated **non-root `USER`**.
2. **Config & Secrets Discipline**: Validate all required environment variables at startup with clear failure messages. Never bake secrets into images, git, or client bundles.
3. **CI/CD & Quality Gates**: Every push/PR pipeline must run lint, typecheck, unit tests, secret scan (`./scripts/gate.sh`), and reproducible build checks before deployment.
4. **Reverse Proxy & Rollouts**: Configure TLS, security headers, WebSocket upgrade headers, graceful shutdown (`SIGTERM`), `/healthz` + `/readyz` probes, and rolling/canary zero-downtime deployments.
5. **Observability**: Emit structured JSON logs with correlation/request IDs, latency metrics, and actionable error alerts.
