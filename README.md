# Coding Brain

Unified engineering brain skill & plugin bundle for **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**. Enforces deep planning before coding, user approval gates, subagent-only execution, and cross-session memory.

## Install with `npx`

```bash
# Install for Antigravity, ~/.agents/skills, Claude Code, and Codex
npx -y github:eistiakahmed/coding-brain install all
```

Or install for a specific agent:

```bash
npx -y github:eistiakahmed/coding-brain install antigravity
npx -y github:eistiakahmed/coding-brain install claude
npx -y github:eistiakahmed/coding-brain install codex
npx -y github:eistiakahmed/coding-brain install agents
npx -y github:eistiakahmed/coding-brain install cursor
```

## CLI Usage

```bash
# Check environment & installed agent directories
npx -y github:eistiakahmed/coding-brain doctor

# Persistent cross-session memory
npx -y github:eistiakahmed/coding-brain memory add --kind decision --title "..." --summary "..."
npx -y github:eistiakahmed/coding-brain memory query --q "..."
npx -y github:eistiakahmed/coding-brain memory list
```

## License

MIT
