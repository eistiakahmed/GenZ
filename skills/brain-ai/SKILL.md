---
name: brain-ai
description: AI, LLM & RAG Engineering skill for GenZ. Covers RAG chunking & hybrid retrieval, structured outputs & tool-calling, eval harnesses, model cost/latency routing, and prompt-injection defense.
---

# Brain AI, LLM & RAG Engineering

Use this skill when building AI features, RAG pipelines, agentic workflows, or LLM-powered SaaS products.

## Core Standards
1. **Structured Outputs & Boundary Validation**: Enforce JSON Schema / Pydantic / Zod validation on every LLM response and tool call; add retry-with-repair on schema mismatch.
2. **RAG Architecture**:
   - Chunk documents semantically (by heading/section with overlap, preserving source URL/file metadata).
   - Prefer **hybrid retrieval** (BM25 full-text + dense vector embeddings + reranking) over raw vector search alone.
   - Ground answers with citations and explicit "I don't know" fallbacks when retrieval confidence is low.
3. **Prompt-Injection & Trust Boundaries**: Separate system instructions from untrusted user/web/document content; never execute arbitrary shell/SQL/write actions triggered directly from untrusted retrieved text without allowlists or human approval.
4. **Evals, Cost & Latency Routing**: Maintain a versioned eval dataset (golden inputs + expected assertions), route trivial tasks to fast/cheap models and complex planning to stronger models, and set strict per-call timeouts & token budgets.
