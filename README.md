# GenZ

**An FDE-mindset, multi-agent engineering brain for AI coding agents.**

GenZ equips **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor** with strict business-first planning gates, automatic stack routing, 10 specialized subagent roles, deterministic quality gates, and persistent cross-session memory—with zero manual `/skill-name` commands.

---

## Quick Start

Install globally across your coding agents in one command:

```bash
npx -y @eistiakahmed/genz install all
```

Or target a specific agent:

```bash
npx -y @eistiakahmed/genz install antigravity
npx -y @eistiakahmed/genz install claude
npx -y @eistiakahmed/genz install codex
npx -y @eistiakahmed/genz install agents
npx -y @eistiakahmed/genz install cursor
```

*(You can also run directly from GitHub via `npx -y github:eistiakahmed/GenZ install all`.)*

---

## Core Capabilities

| Pillar | What It Does |
| :--- | :--- |
| **Business-First & FDE Delivery** | Maps actors, user flows, MVP scope, integrations, and migrations before UI or code. |
| **Deep Plan & Approval Gate** | Enforces an architectural plan, impact analysis, and explicit user sign-off before edits. |
| **10-Agent Engineering Team** | Coordinates specialized roles: Business Analyst, Architect, Designer, DB Engineer, Implementer, QA, Security, DevOps, Performance, and Reviewer. |
| **18 Self-Contained Built-In Skills** | Ships built-in mastery for Frontend/UI, Backend/API, SQL/DB, Full-Stack, DevOps, System Design, Security (OWASP/STRIDE), Debugging/TDD, Testing/QA, Performance/OTel, AI/LLM/RAG, Git/Release, GSDC FDE, Safety Audit, Mentor/Teacher mode, Memory, and Auto-Skill Maker. |
| **Always-On Auto-Router & Mentor Mode** | Automatically detects your stack and loads the right built-in skill on turn 1 (zero `/skill-name`), while explaining *why* and comparing architectural tradeoffs like a Principal Engineer. |
| **Docs Crawler & Auto-Skill Maker** | Crawls multi-page documentation sites (`genz crawl <url> --register`), extracts structured references, and generates + registers new `SKILL.md` files automatically. |
| **Deterministic Quality Gate** | Runs manifest validation, syntax checks, linters, typechecks, unit tests, and secret scans via `gate.sh`. |
| **Cross-Session Memory** | Stores architectural decisions and bug root causes in `.genz/memory.json` with SQLite FTS5 BM25 search and file locking. |

---

## CLI Reference

```bash
# Check environment, agent directories, and optional companion plugins
npx -y @eistiakahmed/genz doctor

# Check & auto-install supported companion tools (e.g., gitnexus)
npx -y @eistiakahmed/genz setup

# Run the universal quality gate (lint, typecheck, tests, secret scan)
npx -y @eistiakahmed/genz gate

# Crawl multi-page docs & auto-generate + register a new SKILL.md
npx -y @eistiakahmed/genz crawl https://docs.example.com --name my-skill --max-pages 10 --register

# Generate a new SKILL.md from a single documentation URL
npx -y @eistiakahmed/genz learn https://docs.example.com --name my-skill

# Manage persistent cross-session memory
npx -y @eistiakahmed/genz memory add --kind decision --title "..." --summary "..."
npx -y @eistiakahmed/genz memory query --q "..."
npx -y @eistiakahmed/genz memory list
```

---

## Documentation & Standards

- [Feature Specification & Schemas](docs/features/genz.md)
- [Engineering Documentation & Legacy Standard](docs/DOCUMENTATION_STANDARD.md)
- [Installed Skills & Plugins Index](docs/INSTALLED_SKILLS_INDEX.md)

---

## Contributing & License

Contributions are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines and test instructions.

Licensed under the [MIT License](LICENSE).
