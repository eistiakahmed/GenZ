# GenZ

**GenZ** is an open-source, unified engineering brain skill & plugin bundle for **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**. It enforces deep architectural planning before coding, explicit user approval gates, subagent-only execution, automatic skill routing, and persistent cross-session memory.

---

## Install with `npx`

```bash
# Install for Antigravity, ~/.agents/skills, Claude Code, and Codex
npx -y github:eistiakahmed/GenZ install all
```

Or install for a specific agent:

```bash
npx -y github:eistiakahmed/GenZ install antigravity
npx -y github:eistiakahmed/GenZ install claude
npx -y github:eistiakahmed/GenZ install codex
npx -y github:eistiakahmed/GenZ install agents
npx -y github:eistiakahmed/GenZ install cursor
```

---

## CLI Usage

```bash
# Check environment, agent directories, and optional companion plugins
npx -y github:eistiakahmed/GenZ doctor

# Check & auto-install supported companion tools (gitnexus)
npx -y github:eistiakahmed/GenZ setup

# Run universal quality gate (syntax, lint, typecheck, tests, secret scan)
npx -y github:eistiakahmed/GenZ gate

# Generate a new SKILL.md from any documentation URL
npx -y github:eistiakahmed/GenZ learn https://docs.example.com --name my-skill

# Persistent cross-session memory (SQLite FTS5 + JSON)
npx -y github:eistiakahmed/GenZ memory add --kind decision --title "..." --summary "..."
npx -y github:eistiakahmed/GenZ memory query --q "..."
npx -y github:eistiakahmed/GenZ memory list
```

---

## How GenZ Works

Every non-trivial task follows a strict 6-stage pipeline enforced by `rules/AGENTS.md` and `skills/genz/SKILL.md`:

```text
[1. Recall Memory] -> [2. Impact Analysis] -> [3. Deep Plan & User Approval] -> [4. Subagent Implementation & Tests] -> [5. Subagent Review & Verify] -> [6. Capture Memory]
```

1. **Recall Memory**: Queries `.genz/memory.json` (project) or `~/.genz/memory.json` (global) for prior architectural decisions and bug root causes.
2. **Impact Analysis**: Traces callers and dependents using `gitnexus impact` (or `rg` fallback) before touching shared interfaces.
3. **Deep Plan & User Approval (Hard Gate)**: Presents files, data models, API contracts, blast radius, error boundaries, and verification commands—and **stops for explicit user approval** before editing.
4. **Subagent Implementation & Tests**: Delegates code and tests to subagents (`Brain Implementer` / `workflows/genz_pipeline.py`) using minimal, clean diffs.
5. **Subagent Review & Verify**: Runs tests/linters after the final edit and audits the diff via `Brain Reviewer`.
6. **Capture Memory**: Saves durable decisions and non-obvious bug root causes for future sessions.

### Auto-Skill Routing
You never need to type `/skill-name`. Plain-language requests automatically route to the matching domain skill (`genz`, `brain-memory`, `brain-fullstack`, or installed companion plugins like `gitnexus`, `ponytail`, `gstack`, `ecc-fullstack-kit`, `uizze`, and `gsd-core`). See [`docs/INSTALLED_SKILLS_INDEX.md`](docs/INSTALLED_SKILLS_INDEX.md) for the full catalog.

---

## Repository Structure

```text
GenZ/
├── plugin.json                    # Antigravity plugin manifest
├── hooks.json                     # Deterministic PreToolUse / PostToolUse lifecycle hooks
├── package.json                   # @eistiakahmed/genz npx package manifest
├── bin/cli.mjs                    # Cross-platform CLI (install, setup, memory, doctor)
├── AGENTS.md                      # Universal agent invariants
├── CLAUDE.md                      # Claude Code instructions
├── .cursor/rules/genz.mdc         # Cursor always-apply rules
├── rules/AGENTS.md                # Antigravity plugin invariants
├── skills/
│   ├── genz/SKILL.md              # Primary orchestrator & auto-skill router
│   ├── brain-design/SKILL.md      # Figma-to-Production UI/UX skill
│   ├── brain-architect-system/SKILL.md # System Design, Scalability & Business Solutions
│   ├── brain-memory/SKILL.md      # Cross-session memory skill
│   └── brain-fullstack/SKILL.md   # Full-stack backend + UI/UX router
├── references/stacks/             # Progressive-disclosure playbooks (MERN, Python/AI, Flutter, Laravel/.NET/Rust, DevOps)
├── agents/                        # 10 specialized subagent roles (architect, BA, designer, DB, implementer, QA, security, DevOps, performance, reviewer)
├── scripts/
│   ├── memory_store.py            # Zero-dependency SQLite FTS5 + JSON memory CLI
│   ├── skill_from_url.py          # SSRF-safe documentation URL to SKILL.md generator
│   ├── gate.sh                    # Universal stack-aware quality gate runner
│   ├── hooks/                     # PreToolUse & PostToolUse shell guardrails
│   └── install.sh                 # Shell installer
├── workflows/
│   └── genz_pipeline.py           # Multi-agent run_workflow pipeline
├── docs/
│   ├── DOCUMENTATION_STANDARD.md    # Pre-work, post-work, issue & legacy documentation standard
│   ├── INSTALLED_SKILLS_INDEX.md  # Full installed skills & plugins index
│   └── features/genz.md           # Feature specification & schemas
├── tests/                         # Node CLI & Python unit tests
├── CONTRIBUTING.md                # Open-source contribution guide
└── LICENSE                        # MIT License
```

---

## Running Tests

```bash
node --test tests/test_cli.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

---

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding new skills, updating routing rules, and submitting pull requests.

## License

[MIT](LICENSE)
