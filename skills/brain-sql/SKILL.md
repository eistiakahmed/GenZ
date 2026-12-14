---
name: brain-sql
description: Principal Database & SQL Engineering skill for GenZ. Covers relational schema design (1NF-3NF), indexing (B-Tree, composite, partial, GIN, BRIN), EXPLAIN ANALYZE, ACID/locking, zero-downtime migrations, and N+1 elimination.
---

# Brain SQL & Database Engineering

Use this skill for any database schema, SQL query, ORM layer, migration, or query performance task.

## Core Standards
1. **Schema Design & Normalization**: Start normalized (3NF) with explicit primary keys, foreign key constraints, `NOT NULL` defaults, and audit timestamps (`created_at`, `updated_at`). Denormalize only for proven read hot paths with clear sync rules.
2. **Indexing Mastery**:
   - Index all foreign keys and frequent `WHERE` / `ORDER BY` / `JOIN` columns.
   - Follow the **left-most prefix rule** for composite B-Tree indices (`(tenant_id, created_at DESC)`).
   - Use **partial indices** for filtered states (`WHERE deleted_at IS NULL`), **GIN** for `JSONB`/arrays/full-text, and **BRIN** for append-only time-series tables.
3. **Query Engineering**:
   - Always use parameterized queries or type-safe query builders/ORMs (zero string concatenation / zero SQL injection).
   - Prefer keyset (cursor) pagination over deep `OFFSET`. Use CTEs and window functions cleanly, and verify hot queries with `EXPLAIN (ANALYZE, BUFFERS)`.
   - Eliminate N+1 queries using eager loading (`JOIN`, `IN (...)`, `with()`, `include`).
4. **ACID & Concurrency**: Wrap multi-step state transitions in transactions; use `SELECT ... FOR UPDATE` or optimistic locking (`version` column) for inventory/balance updates; acquire locks in a consistent order to avoid deadlocks.
5. **Zero-Downtime Migrations**: Use expand-contract (add nullable column → backfill in batches → switch reads/writes → drop old column). Use `CREATE INDEX CONCURRENTLY` on Postgres. **Always flag destructive DDL (`DROP`, `TRUNCATE`, column drops) for explicit user approval before running.**
