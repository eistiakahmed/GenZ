---
name: brain-performance
description: Performance, Profiling & Observability skill for GenZ. Covers Core Web Vitals (LCP/CLS/INP), frontend profiling, backend p95/p99 latency budgets, SQL tuning, OpenTelemetry tracing, and memory-leak debugging.
---

# Brain Performance & Observability

Use this skill when diagnosing slow pages, high API latency, memory leaks, or setting production SLOs and tracing.

## Core Standards
1. **Measure First, Optimize Second**: Always capture a baseline (Lighthouse/CWV, `EXPLAIN (ANALYZE, BUFFERS)`, profiler trace, or `k6` p95/p99) before changing code—never guess bottlenecks.
2. **Frontend & Core Web Vitals**:
   - **LCP < 2.5s**: Preload hero media, optimize images (WebP/AVIF, explicit width/height), avoid render-blocking bundles.
   - **CLS < 0.1**: Reserve layout space for images, skeletons, and async banners.
   - **INP < 200ms**: Avoid heavy main-thread work on click/type; virtualize large lists and memoize expensive subtrees only when profiling proves re-render cost.
3. **Backend & Data Latency**: Eliminate N+1 queries, add composite/partial DB indices, cache hot reads in Redis with explicit TTLs + stampede protection, and move slow I/O to async queues.
4. **Observability & Memory**: Propagate request/correlation IDs (OpenTelemetry), track error rates + p95/p99 histograms, and audit event listeners/caches/unclosed handles for memory leaks.
