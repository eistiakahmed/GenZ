# Coding Brain

**Coding Brain** is a unified **Code Agents Engineering** plugin for Google Antigravity. It acts as an always-on engineering orchestrator that combines codebase intelligence, persistent cross-session memory, multi-agent planning/coding/review pipelines, and **automatic skill routing** across all your installed Antigravity plugins—without requiring you to memorize or type `/skill-name` commands.

---

## Why Coding Brain?

Installing dozens of plugins (`gsd-core`, `gstack`, `superpowers`, `gitnexus`, `ecc-fullstack-kit`, `ponytail`, `uizze`, `unslop`, `claude-seo`, etc.) gives you massive capability—but loading them all blindly causes context bloat and conflicting workflows.

**Coding Brain solves this** by sitting on top as a single lightweight orchestrator:
- **Automatic Intent-to-Skill Routing**: Describe what you want in plain language (or any language); Coding Brain automatically detects the domain and loads only the exact skill(s) needed.
- **Zero Blind Coding**: Enforces memory recall → codebase impact analysis → architectural plan → implementation → verification → memory capture.
- **Minimal, Production-Grade Diffs**: Combines `ponytail` minimal-diff discipline with `gstack` / `security-audit` verification.
- **Cross-Session Memory**: Remembers architectural decisions, bug root causes, and repo conventions across sessions in `.coding-brain/memory.json`.

---

## Architecture & Execution Pipeline

```mermaid
flowchart LR
  U["User Request (Plain Language)"] --> R["Auto-Skill Router (rules/AGENTS.md)"]
  R --> M1["1. Recall Memory (memory_store.py)"]
  M1 --> I["2. Impact Analysis (gitnexus / rg)"]
  I --> P["3. Plan & Approve (brain-architect)"]
  P --> E["4. Implement & Test (brain-implementer / run_workflow)"]
  E --> V["5. Review & Verify (brain-reviewer + ponytail + gstack)"]
  V --> M2["6. Capture Learnings (memory_store.py)"]
```

### Pipeline Stages

| Stage | What Happens | Tools / Assets Used |
| :--- | :--- | :--- |
| **1. Recall Memory** | Queries project & global memory for prior decisions and bug root causes on touched files. | `scripts/memory_store.py query` |
| **2. Impact Analysis** | Traces callers, dependents, and blast radius before any edit. | `gitnexus impact` (or `rg` fallback) |
| **3. Plan & Approve** | Outlines files, schemas, API contracts, and error boundaries; awaits user approval. | `brain-architect`, `coding-brain` |
| **4. Implement & Test** | Executes minimal, strictly typed changes with unit/integration tests. | `brain-implementer`, `workflows/coding_brain_pipeline.py` |
| **5. Review & Verify** | Audits diff for security, edge cases, dead code, and runs tests after the final edit. | `brain-reviewer`, `ponytail-review`, `gstack` (`/review`, `/cso`) |
| **6. Capture Memory** | Saves durable architectural decisions or non-obvious bug fixes for future sessions. | `scripts/memory_store.py add` |

---

## Automatic Skill Routing (No `/skill-name` Needed)

You never have to type `/skill-name`. Whenever your request matches a domain below, `rules/AGENTS.md` and `skills/coding-brain/SKILL.md` automatically route to the right installed plugin/skill:

| When You Ask For... | Coding Brain Automatically Uses... |
| :--- | :--- |
| **New feature / project roadmap / spec** | `gsd-core` (`gsd-spec-phase`, `gsd-plan-phase`), `superpowers` (`brainstorming`, `writing-plans`), `gstack` (`office-hours`, `plan-eng-review`) |
| **Tracing bugs, callers, or refactor impact** | `gitnexus` (`gitnexus-exploring`, `gitnexus-impact-analysis`, `gitnexus-debugging`, `gitnexus-taint-analysis`) |
| **Backend APIs, DB schemas, Docker, Deploy** | `ecc-fullstack-kit` (`api-design`, `backend-patterns`, `fastapi-patterns`, `nestjs-patterns`, `nextjs-turbopack`, `postgres-patterns`, `prisma-patterns`, `redis-patterns`, `docker-patterns`) |
| **Mobile apps (Flutter / React Native / iOS)** | `ecc-fullstack-kit` (`dart-flutter-patterns`, `flutter-dart-code-review`, `react-native-patterns`), `emilkowalski-design` (`animate-expo`, `mobile-native`, `write-swift`) |
| **UI/UX design, layout, redesign, anti-slop** | `uizze` (`ui-design`, `image-to-ui`, `anti-ui-slop`), `unslop`, `taste-skill`, `oil-ui`, `interfaces-dev` (`better-layout`, `better-accessibility`, `better-ui`), `shadcn-ui` |
| **Animations, motion, product demos** | `emilkowalski-design` (`animate`, `choreograph`, `gestures`, `animation-performance`), `dimensional-drawing`, `stageshow`, `tastemaker` |
| **Browser testing, E2E QA, LCP/memory debugging** | `superpowers` (`systematic-debugging`, `test-driven-development`), `anthropic-skills-kit` (`webapp-testing`), `chrome-devtools-plugin`, `gstack` (`qa`, `benchmark`) |
| **Security audit, PR review, minimal diffs** | `ponytail` (`ponytail-review`, `ponytail-audit`), `security-audit-skill`, `gstack` (`cso`, `review`, `ship`), `gravitas-native` |
| **SEO audit, schema markup, GEO** | `claude-seo` (`seo-audit`, `seo-technical`, `seo-schema`, `seo-geo`, `seo-page`) |
| **BigQuery, Spark, Dataflow, GCS** | `data-agent-kit-plugin` (`bigquery-*`, `gcp-dataflow`, `gcp-spark`, `dbt-bigquery`, `google-cloud-storage-*`) |
| **Reverse engineering, Notion, Antigravity SDK** | `rea` (`reverse-engineer-anything`), `notion`, `google-antigravity-sdk`, `google-developer-knowledge` |
| **Swarms, workflows, MCP apps, plugins** | Built-in `run-workflow`, `native_swarm`, `automation`, `mcp-app-development`, `agy-customizations`, `plugin` |

See [`docs/INSTALLED_SKILLS_INDEX.md`](docs/INSTALLED_SKILLS_INDEX.md) for the complete catalog of **722 entries across 37 groups** indexed from your Antigravity environment.

---

## Repository Structure

```text
coding-brain/
├── plugin.json                         # Antigravity plugin manifest
├── README.md                           # Full documentation & routing guide
├── assets/
│   └── logo.svg                        # Plugin icon (128x128 SVG)
├── docs/
│   ├── INSTALLED_SKILLS_INDEX.md       # Complete catalog of installed skills & plugins
│   └── features/
│       └── coding-brain.md             # Architecture spec, schema & error boundaries
├── rules/
│   └── AGENTS.md                       # Always-on invariants & auto-skill routing rules
├── skills/
│   ├── coding-brain/SKILL.md           # Primary orchestrator & domain router
│   ├── brain-memory/SKILL.md           # Cross-session memory skill
│   └── brain-fullstack/SKILL.md        # Full-stack backend + UI/UX router
├── agents/
│   ├── brain-architect.md              # Read-only impact & architecture subagent
│   ├── brain-implementer.md            # TDD & minimal-diff execution subagent
│   └── brain-reviewer.md               # Security, quality & diff audit subagent
├── scripts/
│   └── memory_store.py                 # Zero-dependency persistent memory CLI
├── workflows/
│   └── coding_brain_pipeline.py        # Multi-agent run_workflow orchestration script
└── tests/
    └── test_memory_store.py            # Unit tests for memory_store.py
```

---

## Installation (Multi-Agent: Antigravity, Claude Code, Codex, Cursor, Windsurf)

### Option A: One-Command `npx` (Recommended — No Clone Needed)

Run directly from GitHub right away (or from npm once published):

```bash
# Install for Antigravity, ~/.agents/skills, Claude Code, and Codex at once
npx -y github:eistiakahmed/coding-brain install all

# Or target a single agent:
npx -y github:eistiakahmed/coding-brain install antigravity
npx -y github:eistiakahmed/coding-brain install claude
npx -y github:eistiakahmed/coding-brain install codex
npx -y github:eistiakahmed/coding-brain install agents
npx -y github:eistiakahmed/coding-brain install cursor

# Diagnostics & memory CLI via npx
npx -y github:eistiakahmed/coding-brain doctor
npx -y github:eistiakahmed/coding-brain memory query --q "auth"
```

*(Once published to npm with `npm publish --access public`, replace `github:eistiakahmed/coding-brain` with `@eistiakahmed/coding-brain`.)*

### Option B: Git Clone + Local Installer

```bash
git clone https://github.com/eistiakahmed/coding-brain.git ~/.gemini/antigravity/scratch/coding-brain
cd ~/.gemini/antigravity/scratch/coding-brain
./scripts/install.sh all
```

### Universal MCP Server Setup (`npx` or `scripts/mcp_server.py`)

Any MCP-compatible agent (Antigravity, Claude Code, Cursor, Codex, Windsurf) can call `brain_memory_add`, `brain_memory_query`, and `brain_memory_list` natively over `stdio`:

```json
{
  "mcpServers": {
    "coding-brain-memory": {
      "command": "npx",
      "args": ["-y", "github:eistiakahmed/coding-brain", "mcp"]
    }
  }
}
```

Or run `scripts/mcp_server.py` directly via [`mcp_config.json`](mcp_config.json).

> **Project-level instructions**: Root [`AGENTS.md`](AGENTS.md) (Codex / Gemini CLI / Antigravity) and [`CLAUDE.md`](CLAUDE.md) (Claude Code) are included so any agent opening this repo picks up the rules automatically.

### Prerequisites & Graceful Degradation

- **Required**: Python 3.10+ (stdlib only—no `pip install` needed).
- **Optional Companion Plugins**: `coding-brain` works standalone using Antigravity's built-in tools (`rg`, `run-workflow`, `invoke_subagent`), and automatically delegates to companion plugins (`gitnexus`, `ponytail`, `gstack`, `ecc-fullstack-kit`, `gsd-core`, `superpowers`, `uizze`, `unslop`, `claude-seo`, `data-agent-kit-plugin`) **if** they are installed. If a companion plugin is absent, `coding-brain` falls back cleanly to built-in tools.

---

## Persistent Memory CLI (`scripts/memory_store.py`)

`memory_store.py` uses Python's standard library only (zero `pip` dependencies) and writes atomically via a temporary file + `os.replace()` so interrupted runs never corrupt your memory file.

- **Project scope** (default): `<workspace>/.coding-brain/memory.json`
- **Global scope**: `~/.coding-brain/memory.json`

### Commands

```bash
# Add a decision, bugfix, pattern, or architecture entry
python3 scripts/memory_store.py add \
  --kind decision \
  --title "Use atomic temp-file writes for memory store" \
  --summary "Prevents partial JSON corruption on interrupted runs." \
  --tags "storage,reliability" \
  --files "scripts/memory_store.py" \
  --scope project

# Query entries (case-insensitive search across title, summary, tags, and files)
python3 scripts/memory_store.py query --q "atomic" --kind decision --limit 5

# List recent entries
python3 scripts/memory_store.py list --scope project --limit 20
```

Valid `--kind` values: `decision`, `bugfix`, `pattern`, `architecture`.

---

## Multi-Agent Workflow (`workflows/coding_brain_pipeline.py`)

For large tasks spanning multiple modules, Antigravity's `run_workflow` tool can execute `workflows/coding_brain_pipeline.py` with:
- `args["task"]`: Description of the feature or refactor
- `args["modules"]` *(optional)*: List of modules to fan out across parallel `Brain Implementer` agents

The workflow runs three sequential phases:
1. **Impact & Architecture** (`Brain Architect`)
2. **Implementation** (parallel `Brain Implementer` agents per module)
3. **Review & Verification** (`Brain Reviewer`)

---

## Running Tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```
