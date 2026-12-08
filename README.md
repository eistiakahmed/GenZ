# GenZ

Unified engineering brain skill & plugin bundle for **Antigravity**, **Claude Code**, **OpenAI Codex**, and **Cursor**. Enforces deep planning before coding, user approval gates, subagent-only execution, and cross-session memory.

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

## CLI Usage

```bash
# Check environment & installed agent directories
npx -y github:eistiakahmed/GenZ doctor

# Check & auto-install supported companion tools (gitnexus)
npx -y github:eistiakahmed/GenZ setup

# Persistent cross-session memory
npx -y github:eistiakahmed/GenZ memory add --kind decision --title "..." --summary "..."
npx -y github:eistiakahmed/GenZ memory query --q "..."
npx -y github:eistiakahmed/GenZ memory list
```

## License

MIT
