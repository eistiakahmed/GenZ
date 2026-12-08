# Laravel, .NET & Rust Playbook

## Laravel (PHP)
- Validate requests with `FormRequest` classes; keep controllers thin and move business logic into `Actions`/`Services`.
- Prevent N+1 queries with `with(...)` eager loading and queue heavy jobs (`ShouldQueue`). Verify with `php artisan test`.

## .NET (C# / ASP.NET Core)
- Use Minimal APIs or Clean Architecture (`Api` → `Application` → `Domain` → `Infrastructure`), DTO validation, `CancellationToken` propagation, and `AsNoTracking()` on read queries in EF Core. Verify with `dotnet test`.

## Rust (Axum / Tokio)
- Never use `.unwrap()` or `.expect()` in production request paths; propagate typed errors via `thiserror` / `anyhow` and `Result`.
- Keep CPU-bound work off Tokio's async executor (`spawn_blocking`). Verify with `cargo clippy -- -D warnings` and `cargo test`.
