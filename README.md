<div align="center">

<a href="https://eistiakahmed.github.io/GenZ/">
  <img src="https://raw.githubusercontent.com/eistiakahmed/GenZ/main/assets/hero-banner.svg" alt="GenZ - Engineering Brain for AI Coding Agents" width="100%" />
</a>

<br />
<br />

<p>
  <a href="https://eistiakahmed.github.io/GenZ/">
    <img src="https://img.shields.io/badge/website-live-4328D6?style=flat-square" alt="Live Website" />
  </a>
  <a href="https://www.npmjs.com/package/@eistiakahmed/genz">
    <img src="https://img.shields.io/npm/v/@eistiakahmed/genz?style=flat-square&color=4F7CFF&label=npm" alt="npm version" />
  </a>
  <a href="https://www.npmjs.com/package/@eistiakahmed/genz">
    <img src="https://img.shields.io/npm/dt/@eistiakahmed/genz?style=flat-square&color=0EA5E9&label=downloads" alt="npm downloads" />
  </a>
  <a href="https://github.com/eistiakahmed/GenZ/blob/main/LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-1E293B?style=flat-square" alt="MIT License" />
  </a>
  <img src="https://img.shields.io/badge/node-%3E%3D18-1E293B?style=flat-square" alt="Node 18+" />
  <img src="https://img.shields.io/badge/skills-20%20built--in-4F46E5?style=flat-square" alt="20 Built-In Skills" />
</p>

<p>
  <a href="https://eistiakahmed.github.io/GenZ/"><strong>Live Site</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#quick-start"><strong>Quick Start</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#how-it-works"><strong>Workflow</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#core-capabilities"><strong>Capabilities</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#skills-and-agents"><strong>Skills &amp; Agents</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#cli-reference"><strong>CLI</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="#documentation"><strong>Docs</strong></a>
</p>

<p>
  <strong>Built for real production codebases and daily vibe coding.</strong><br />
  GenZ gives <strong>Antigravity</strong>, <strong>Claude Code</strong>, <strong>OpenAI Codex</strong>, and <strong>Cursor</strong> a senior engineering workflow: interview before coding, read compact project context instead of rescanning your whole repo, audit blast radius before big edits, and verify with deterministic quality gates.
</p>

</div>

---

## Quick Start

Install GenZ globally across all supported AI coding agents in one command:

```bash
npx -y @eistiakahmed/genz install all
```

Or target one specific agent:

```bash
npx -y @eistiakahmed/genz install antigravity
npx -y @eistiakahmed/genz install claude
npx -y @eistiakahmed/genz install codex
npx -y @eistiakahmed/genz install agents
npx -y @eistiakahmed/genz install cursor
```

Inside any production repository, scaffold persistent context, daily progress tracking, and project rules:

```bash
npx -y @eistiakahmed/genz init
```

Verify your local runtimes, agent paths, and optional companion plugins:

```bash
npx -y @eistiakahmed/genz doctor
```

---

## How It Works

<div align="center">
  <img src="https://raw.githubusercontent.com/eistiakahmed/GenZ/main/assets/workflow.svg" alt="The GenZ Production Loop" width="100%" />
</div>

<br />

1. **Read Project Context First**: Loads `docs/PROJECT_CONTEXT.md`, `docs/PROGRESS.md`, and `.genz/memory.json` so agents open only relevant files instead of re-reading the entire codebase on every turn.
2. **Interview Before Planning**: Asks focused questions about actors, permissions, state transitions ("what happens next?"), edge cases, and production invariants. Shares Option A (Recommended) vs. Option B tradeoffs and waits for approval. Never invents business logic on its own.
3. **3-Step Safety Audit**: Maps callers and blast radius (`gitnexus impact` or `grep`), writes the pre-work spec in `docs/`, checks regression risks, and pauses until you confirm (`Proceed` or `Approved`). Quick 1-2 line fixes without ambiguity skip the heavy ceremony to save quota.
4. **Build and Verify**: Ships minimal diffs inline or through specialized subagents, then validates manifests, syntax, TypeScript types, unit tests, and secret scans via `gate.sh`.
5. **Sync Progress and Memory**: Updates `docs/PROGRESS.md` (done today, in progress, remaining for tomorrow, incoming backlog) and saves architectural decisions to SQLite FTS5 memory.

---

## Core Capabilities

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Interactive Business-Logic Interview</h3>
      <p>
        Stops AI from guessing pricing, auth, or workflow rules. Runs <code>brain-interview</code> to ask 3-5 targeted questions, propose Option A/B tradeoffs, and lock confirmed rules before planning or coding.
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>Persistent Context &amp; Daily Progress</h3>
      <p>
        <code>genz init</code> and <code>brain-project-sync</code> maintain <code>docs/PROJECT_CONTEXT.md</code> and <code>docs/PROGRESS.md</code> so every new chat resumes fast, protects live logic, and uses far fewer tokens.
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Forward-Deployed Engineering (FDSE)</h3>
      <p>
        Built-in <code>brain-fde</code> playbooks for embedded client discovery, keeping client quirks in thin adapters away from core product logic, safe dirty-data migrations, and clean team roll-offs.
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>Companion Plugin Synergy</h3>
      <p>
        Works cleanly alongside <code>ponytail</code>, <code>gstack</code>, <code>superpowers</code>, <code>ecc-fullstack-kit</code>, <code>impeccable</code>, <code>security-audit-skill</code>, <code>gsd-core</code>, and <code>rea</code> without overlapping ceremonies.
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Docs Crawler &amp; Auto-Skill Maker</h3>
      <p>
        Crawls public documentation sites (with optional <code>/sitemap.xml</code> seeding and SSRF protection), extracts structured guidance, and generates + registers new <code>SKILL.md</code> files via <code>genz crawl</code>.
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>Deterministic Quality Gate &amp; Memory</h3>
      <p>
        Runs manifest validation, shell syntax checks, local <code>tsc --noEmit</code>, Node/Python/Go/Rust test suites, and secret scans via <code>genz gate</code>, backed by SQLite FTS5 cross-session memory.
      </p>
    </td>
  </tr>
</table>

---

## Skills and Agents

Zero manual `/skill-name` slash commands required. GenZ automatically routes tasks to the right built-in skill and subagent role.

<details>
<summary><strong>Explore all 20 Built-In Skills</strong></summary>

<br />

| Category | Built-In Skills |
| :--- | :--- |
| **Core, Discovery & Safety** | `genz`, `brain-interview`, `brain-project-sync`, `brain-safety-plan`, `brain-mentor`, `brain-fde`, `brain-architect-system` |
| **Full-Stack & Data** | `brain-design`, `brain-backend`, `brain-sql`, `brain-fullstack`, `brain-ai` |
| **Ops, Security & Quality** | `brain-devops`, `brain-security`, `brain-debug`, `brain-testing`, `brain-performance`, `brain-git` |
| **Memory & Skill Generation** | `brain-memory`, `brain-skill-maker` |

</details>

<details>
<summary><strong>Explore all 10 Specialized Subagents</strong></summary>

<br />

| Group | Subagent Roles (`agents/`) |
| :--- | :--- |
| **Planning & Architecture** | `brain-business-analyst`, `brain-architect`, `brain-designer`, `brain-db-engineer` |
| **Execution & Verification** | `brain-implementer`, `brain-qa-tester`, `brain-devops` |
| **Audit & Optimization** | `brain-reviewer`, `brain-security`, `brain-performance` |

</details>

---

## CLI Reference

```bash
# Install globally across Antigravity, Claude Code, Codex, and global agents
npx -y @eistiakahmed/genz install all

# Scaffold docs/PROJECT_CONTEXT.md, docs/PROGRESS.md, and .genz/RULES.md
npx -y @eistiakahmed/genz init [dir] [--force]

# Check Node, Python 3, agent directories, and optional companion plugins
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

---

## Documentation

<div align="center">

| Guide | Purpose |
| :--- | :--- |
| [Feature Specification and State Machine](docs/features/genz.md) | Full architecture, CLI contracts, and companion precedence |
| [Engineering Documentation Standard](docs/DOCUMENTATION_STANDARD.md) | Pre-work specs, issue audits, legacy notes, and daily progress templates |
| [Installed Skills and Plugins Index](docs/INSTALLED_SKILLS_INDEX.md) | Complete catalog of built-in skills and companion integrations |
| [Contributing Guide](CONTRIBUTING.md) | Local development setup, coding standards, and test commands |

<br />

Licensed under the [MIT License](LICENSE). Built by [eistiakahmed](https://github.com/eistiakahmed).

</div>
