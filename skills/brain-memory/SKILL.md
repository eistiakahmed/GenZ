---
name: brain-memory
description: Persistent cross-session memory for Coding Brain. Use to record or recall architectural decisions, bug root causes, and repository patterns across sessions.
---

# Brain Memory

Store and retrieve durable engineering knowledge across sessions using `scripts/memory_store.py`.

## Commands

Resolve the script path at `~/.gemini/config/plugins/coding-brain/scripts/memory_store.py`:

- **Recall before starting**:
  ```bash
  python3 ~/.gemini/config/plugins/coding-brain/scripts/memory_store.py query --q "<keyword>" --limit 10
  ```
- **Record a decision, bugfix, pattern, or architecture note**:
  ```bash
  python3 ~/.gemini/config/plugins/coding-brain/scripts/memory_store.py add \
    --kind decision \
    --title "Short descriptive title" \
    --summary "Why this choice was made, tradeoffs, or root cause." \
    --tags "auth,api" \
    --files "src/auth.py"
  ```
- **List all entries**:
  ```bash
  python3 ~/.gemini/config/plugins/coding-brain/scripts/memory_store.py list --scope project
  ```

## Guidelines
- Only store **durable** facts (architectural tradeoffs, non-obvious bug root causes, repo-specific conventions). Never store secrets, credentials, or transient task chatter.
- Use `--scope global` for cross-project preferences; default `--scope project` writes to `<cwd>/.coding-brain/memory.json`.
