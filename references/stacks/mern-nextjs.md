# MERN / Next.js / TypeScript Playbook

- **Architecture**: Separate `routes/controllers` → `services` → `repositories` (never dump DB queries into React/Next components or route handlers).
- **Next.js App Router**: Default to Server Components; use `"use client"` only for interactive leaves. Validate Server Actions and Route Handlers with **Zod**.
- **Database (Prisma / Drizzle / Mongoose)**: Use parameterized queries, explicit indices on foreign/filter keys, and transactions for multi-step writes. Avoid N+1 queries.
- **Verification**: `tsc --noEmit`, `eslint`, and `vitest`/`jest` or `node --test`.
