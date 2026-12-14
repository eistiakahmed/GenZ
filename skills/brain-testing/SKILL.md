---
name: brain-testing
description: Testing, QA & E2E Automation skill for GenZ. Covers unit/integration testing, Playwright browser E2E, API contract testing, mocking boundaries, load testing, and flaky-test prevention.
---

# Brain Testing & QA Automation

Use this skill when designing test strategies, writing unit/integration/E2E tests, load testing, or eliminating flaky tests.

## Core Testing Pyramid
1. **Unit Tests (Fast, Deterministic)**: Test pure business logic, parsers, validators, and state transitions in isolation. Mock external I/O at clean port/adapter boundaries—never mock the module under test.
2. **Integration & Contract Tests**: Verify real DB queries/migrations, API request/response schemas (Zod/Pydantic/OpenAPI), auth/RBAC enforcement, and error status codes.
3. **Browser E2E Tests (Playwright)**: Cover critical user journeys (signup/login, checkout/core CRUD, error recovery) using stable `getByRole` / `data-testid` selectors—never fragile CSS chains or arbitrary `sleep()`.
4. **Load & Concurrency Testing**: Stress-test hot endpoints with `k6` or Locust to measure p95/p99 latency, connection pool limits, and race conditions (`fcntl`/DB row locks).
5. **Anti-Flake Rules**: Isolate temp dirs/DB state per test, freeze clocks when testing timestamps, and run `./scripts/gate.sh` after the final edit.
