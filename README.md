# GenZ

GenZ is an engineering brain for AI coding agents built for shipping real production software and daily vibe coding without breaking existing business logic.

It gives **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor** a disciplined senior workflow: interview first so the AI never guesses your business rules, keep compact per-project context and daily progress docs so agents stop burning token limits re-reading your whole repo, run a strict 3-step safety audit before big edits, and verify every change through deterministic tests and quality gates.

## Quick Start

Install GenZ globally across your coding agents:

```bash
npx -y @eistiakahmed/genz install all
```

Or target one agent at a time:

```bash
npx -y @eistiakahmed/genz install antigravity
npx -y @eistiakahmed/genz install claude
npx -y @eistiakahmed/genz install codex
npx -y @eistiakahmed/genz install agents
npx -y @eistiakahmed/genz install cursor
```

Inside any production repository, scaffold the persistent context, daily progress log, and project rules:

```bash
npx -y @eistiakahmed/genz init
```

Check your environment, Python 3 availability, and installed companion plugins:

```bash
npx -y @eistiakahmed/genz doctor
```

## How It Works

Instead of dumping generic code straight into a live repository, GenZ moves through a clear loop:

1. **Read Project Context First**: Reads `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, and `.genz/memory.json` so agents only open files relevant to the current task instead of scanning every folder on every turn.
2. **Interview Before Planning**: Asks focused questions about actors, permissions, state transitions ("what happens next?"), edge cases, and production invariants. Proposes Option A (Recommended) vs. Option B with clear tradeoffs, and waits for approval. Never invents business logic on its own.
3. **Pre-Work Safety Audit**: Maps callers and blast radius (`gitnexus impact` or `grep`), writes the pre-work spec in `docs/`, checks regression risks, and pauses until you confirm (`Proceed` or `Approved`). Quick 1-2 line fixes without ambiguity skip the heavy ceremony so token usage stays low.
4. **Build and Verify**: Keeps changes minimal (`gate.sh`, syntax checks, tests, typecheck, and secret scan) while delegating heavy parallel work to specialized subagent roles.
5. **Sync Daily Progress and Memory**: Updates `docs/PROGRESS.md` (done today, in progress, remaining for tomorrow, and incoming backlog) and saves architectural decisions to SQLite FTS5 memory.

## Core Capabilities

| Area | What GenZ Provides |
| :--- | :--- |
| **Interactive Business-Logic Interview** | Asks clarifying questions, recommends Option A/B approaches, and waits for confirmation before planning or writing logic (`brain-interview`). |
| **Persistent Project Context and Progress** | Tracks business rules, architecture maps, done today, in progress, tomorrow's queue, and mid-day tasks (`brain-project-sync` + `genz init`). |
| **20 Built-In Skills** | Self-contained skills covering Frontend/UI, Backend/API, SQL/DB, Full-Stack, System Design, DevOps, Security, Debugging/TDD, Testing/QA, Performance, AI/RAG, Git, FDE, Mentor mode, Memory, and Skill Crawling. Zero manual `/skill-name` commands required. |
| **10 Specialized Subagents** | Dedicated agent prompts for Business Analyst, Architect, Designer, DB Engineer, Implementer, QA Tester, Security, DevOps, Performance, and Reviewer. |
| **Forward-Deployed Engineering (FDSE)** | Practical workflows for embedded client discovery, keeping client integrations cleanly separated from core product logic, dirty data migrations, and clean team handoffs (`brain-fde`). |
| **Companion Synergy** | Coordinates cleanly when paired with `ponytail`, `gstack`, `superpowers`, `ecc-fullstack-kit`, `impeccable`, `security-audit-skill`, `gsd-core`, and `rea` without duplicate ceremonies. |
| **Docs Crawler and Skill Maker** | Crawls public documentation pages (with optional `/sitemap.xml` seeding and SSRF protection) and generates + registers new `SKILL.md` files (`genz crawl`). |
| **Deterministic Quality Gate** | Validates manifests, checks bash/Python/JS syntax, runs `tsc`, executes project tests, and scans tracked files for accidental secrets (`genz gate`). |
| **Cross-Session Memory** | Stores project and global decisions/root causes in `.genz/memory.json` with SQLite FTS5 BM25 search and OS file locking (`genz memory`). |

## CLI Reference

```bash
# Scaffold docs/PROJECT_CONTEXT.md, docs/PROGRESS.md, and .genz/RULES.md
npx -y @eistiakahmed/genz init [dir] [--force]

# Check runtimes, agent paths, and optional companion plugins
npx -y @eistiakahmed/genz doctor

# Check and optionally install companion CLI tools (gitnexus)
npx -y @eistiakahmed/genz setup

# Run the universal quality gate in the current repository
npx -y @eistiakahmed/genz gate

# Crawl multi-page docs (with optional /sitemap.xml seeding) and register a skill
npx -y @eistiakahmed/genz crawl https://docs.example.com --name my-skill --max-pages 10 --sitemap --register

# Generate a single-page SKILL.md from one documentation URL
npx -y @eistiakahmed/genz learn https://docs.example.com --name my-skill

# Add, query, or list persistent cross-session memory
npx -y @eistiakahmed/genz memory add --kind decision --title "..." --summary "..."
npx -y @eistiakahmed/genz memory query --q "..."
npx -y @eistiakahmed/genz memory list
```

## Documentation

- [Feature Specification and State Machine](docs/features/genz.md)
- [Engineering Documentation and Progress Standard](docs/DOCUMENTATION_STANDARD.md)
- [Installed Skills and Plugins Index](docs/INSTALLED_SKILLS_INDEX.md)

## Contributing and License

Pull requests and bug reports are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup, coding standards, and test steps.

Licensed under the [MIT License](LICENSE).
