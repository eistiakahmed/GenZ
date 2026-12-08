# Python / FastAPI / AI Engineering Playbook

- **FastAPI & Pydantic v2**: Validate all inputs/outputs with strict Pydantic models. Keep endpoints thin; move business logic to `services/` and DB access to async repositories.
- **Async & Concurrency**: Never block the event loop with sync I/O (`requests`, `time.sleep`); use `httpx.AsyncClient` or background tasks/workers.
- **AI / LLM Systems**: Validate structured LLM outputs, isolate untrusted user/web text from system instructions (prompt-injection boundary), set timeouts/retries, and add eval test cases.
- **Verification**: `ruff check .`, `mypy` / `pyright`, and `pytest` / `unittest`.
