---
name: brain-backend
description: Backend & API Engineering skill for GenZ. Covers REST/GraphQL/gRPC design, Clean & Hexagonal Architecture, strict boundary validation, caching, background queues, and error hierarchies.
---

# Brain Backend & API Engineering

Use this skill for any backend service, REST/GraphQL/gRPC API, microservice, or server-side logic.

## Core Standards
1. **Clean Architecture**: Keep strict separation between `routes/controllers` (HTTP/transport) → `services` (business logic) → `repositories` (data access). Never put business rules or raw queries inside route handlers.
2. **API Ergonomics**: Use consistent resource naming, proper HTTP status codes (`200/201/204/400/401/403/404/409/422/429/500`), cursor/keyset pagination for large datasets, idempotency keys on mutating payment/webhook endpoints, and explicit versioning (`/api/v1/`).
3. **Boundary Validation & Typed Errors**: Validate every external payload with strict schemas (Zod, Pydantic v2, class-validator, Go/Rust structs). Centralize error mapping—never leak stack traces or swallow errors in empty `catch` blocks.
4. **Concurrency, Caching & Queues**: Use Redis for hot reads/rate limiting/distributed locks; offload slow I/O (emails, webhooks, AI inference, exports) to background workers with explicit timeouts, retries, and exponential backoff.
5. **Stack Playbook**: Load the matching file from `references/stacks/` (`mern-nextjs.md`, `python-ai.md`, or `laravel-dotnet-rust.md`).
