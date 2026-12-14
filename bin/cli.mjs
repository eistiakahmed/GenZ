#!/usr/bin/env node
/**
 * GenZ universal CLI entrypoint for npx / npm.
 */

import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_DIR = path.resolve(__dirname, "..");

const VALID_TARGETS = ["antigravity", "claude", "codex", "cursor", "agents", "all"];

const MARKETPLACE_COMPANIONS = [
  "gstack",
  "rea",
  "ponytail",
  "impeccable",
  "superpowers",
  "ecc-fullstack-kit",
  "security-audit-skill",
  "gsd-core",
];

const ALL_COMPANIONS = ["gitnexus", ...MARKETPLACE_COMPANIONS];

const PLUGIN_ITEMS = [
  "plugin.json",
  "hooks.json",
  "README.md",
  "AGENTS.md",
  "CLAUDE.md",
  "assets",
  "docs",
  "rules",
  "skills",
  "references",
  "agents",
  "scripts",
  "workflows",
];

function getHomeDir() {
  return process.env.HOME || os.homedir();
}

function printUsage() {
  console.log(`genz - Unified engineering brain for AI coding agents

Usage:
  npx -y @eistiakahmed/genz <command> [options]

Commands:
  install [target]   Install skills/plugin into agent config (default: all)
                     Targets: ${VALID_TARGETS.join(" | ")}
  init [dir]         Scaffold project context, progress & rule docs (--force to overwrite)
  setup [--dry-run]  Check & auto-install supported companion tools (gitnexus)
  gate [dir]         Run universal quality gate (lint, typecheck, tests, secrets)
  crawl <url>        Crawl multi-page docs & auto-generate a registered SKILL.md
  learn <url>        Generate a new SKILL.md from a single documentation URL
  memory <args...>   Run persistent memory CLI (add | query | list)
  doctor             Check Node, Python 3, gitnexus, and agent directories
  help               Show this help message
`);
}

function copyDirClean(src, dest) {
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.rmSync(dest, { recursive: true, force: true });
  fs.cpSync(src, dest, { recursive: true });
}

function installSkillsTo(destDir) {
  const skillsRoot = path.join(REPO_DIR, "skills");
  fs.mkdirSync(destDir, { recursive: true });
  for (const entry of fs.readdirSync(skillsRoot, { withFileTypes: true })) {
    if (!entry.isDirectory()) continue;
    const src = path.join(skillsRoot, entry.name);
    const dest = path.join(destDir, entry.name);
    copyDirClean(src, dest);
    console.log(`Installed skill '${entry.name}' -> ${dest}`);
  }
}

function installAntigravity(home) {
  const dest = path.join(home, ".gemini", "config", "plugins", "genz");
  // Avoid self-overwrite if already running directly from a symlinked plugin directory.
  if (fs.existsSync(dest) && fs.realpathSync(dest) === fs.realpathSync(REPO_DIR)) {
    console.log(`Antigravity plugin already linked -> ${dest}`);
    return;
  }
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(dest, { recursive: true });
  for (const item of PLUGIN_ITEMS) {
    const src = path.join(REPO_DIR, item);
    if (!fs.existsSync(src)) continue;
    fs.cpSync(src, path.join(dest, item), { recursive: true });
  }
  console.log(`Installed Antigravity plugin -> ${dest}`);
}

function installCursor(cwd) {
  const src = path.join(REPO_DIR, ".cursor", "rules", "genz.mdc");
  const destDir = path.join(cwd, ".cursor", "rules");
  const dest = path.join(destDir, "genz.mdc");
  fs.mkdirSync(destDir, { recursive: true });
  fs.copyFileSync(src, dest);
  console.log(`Installed Cursor rule -> ${dest}`);
}

function runInstall(target = "all") {
  if (!VALID_TARGETS.includes(target)) {
    console.error(`Error: unknown install target '${target}'. Expected one of: ${VALID_TARGETS.join(", ")}`);
    process.exit(1);
  }
  const home = getHomeDir();
  const actions = {
    antigravity: () => installAntigravity(home),
    agents: () => installSkillsTo(path.join(home, ".agents", "skills")),
    claude: () => installSkillsTo(path.join(home, ".claude", "skills")),
    codex: () => installSkillsTo(path.join(home, ".codex", "skills")),
    cursor: () => installCursor(process.cwd()),
  };

  if (target === "all") {
    actions.antigravity();
    actions.agents();
    actions.claude();
    actions.codex();
    return;
  }
  actions[target]();
}

function runPythonScript(relPath, extraArgs) {
  const scriptPath = path.join(REPO_DIR, relPath);
  const res = spawnSync("python3", [scriptPath, ...extraArgs], {
    stdio: "inherit",
    cwd: process.cwd(),
  });
  if (res.error) {
    if (res.error.code === "ENOENT") {
      console.error("Error: 'python3' was not found on PATH. Python 3.10+ is required.");
    } else {
      console.error(`Error running ${relPath}: ${res.error.message}`);
    }
    process.exit(1);
  }
  process.exit(res.status ?? 0);
}

function buildInitTemplates(today) {
  return [
    [
      "docs/PROJECT_CONTEXT.md",
      `# Project Context

## 1. Confirmed Business Logic & Domain Rules
- Actors, roles, permissions, pricing/billing rules, and state transitions confirmed by the developer.

## 2. Production Invariants (Do Not Break)
- Live endpoints, database contracts, webhooks, and external SLAs that must remain backward-compatible.

## 3. Architecture & File Map
- Key entrypoints, services, schemas, and tests (open only relevant files instead of scanning the whole repo).

## 4. Active Rules & Subagent Focus
- Project conventions, verification commands, and companion plugins active in this workspace.
`,
    ],
    [
      "docs/PROGRESS.md",
      `# Project Progress

Last Updated: ${today}

## Completed Today
- [ ] Initialize GenZ project context and progress tracking

## In Progress
- [ ] None

## Remaining / Next Session
- [ ] Capture confirmed business logic in docs/PROJECT_CONTEXT.md via brain-interview

## Incoming / Backlog
- [ ] Add new client or developer tasks here as they arrive

## Key Decisions
- Record approved Option A/B choices and tradeoffs here.
`,
    ],
    [
      ".genz/RULES.md",
      `# GenZ Project Rules

1. Read \`docs/PROJECT_CONTEXT.md\` and \`docs/PROGRESS.md\` before scanning the repository.
2. Never invent business logic: run \`brain-interview\` (ask questions + Option A/B tradeoffs + wait for explicit approval) before planning or coding.
3. Run \`brain-safety-plan\` before multi-file, schema, or auth changes.
4. Update \`docs/PROGRESS.md\` (done today, in progress, remaining, incoming) and run \`gate.sh\` after changes.
`,
    ],
  ];
}

function runInit(extraArgs) {
  let force = false;
  let targetArg = ".";
  let hasPositional = false;
  for (const arg of extraArgs) {
    if (arg === "--force" || arg === "-f") {
      force = true;
    } else if (arg === "-h" || arg === "--help") {
      console.log("Usage: npx -y @eistiakahmed/genz init [dir] [--force]");
      return;
    } else if (arg.startsWith("-")) {
      console.error(`Error: unknown option '${arg}' for init`);
      process.exit(1);
    } else if (!hasPositional) {
      targetArg = arg;
      hasPositional = true;
    }
  }

  const targetRoot = path.resolve(targetArg);
  const today = new Date().toISOString().slice(0, 10);
  for (const [relPath, content] of buildInitTemplates(today)) {
    const dest = path.join(targetRoot, relPath);
    if (fs.existsSync(dest) && !force) {
      console.log(`Exists (skipped): ${dest}`);
      continue;
    }
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.writeFileSync(dest, content, "utf-8");
    console.log(`Created: ${dest}`);
  }
}

function runDoctor() {
  const home = getHomeDir();
  const py = spawnSync("python3", ["--version"], { encoding: "utf-8" });
  const pyStatus = py.status === 0 ? (py.stdout || py.stderr).trim() : "MISSING";
  const git = spawnSync("git", ["--version"], { encoding: "utf-8" });
  const gitStatus = git.status === 0 ? git.stdout.trim() : "MISSING";

  console.log("GenZ Doctor:");
  console.log(`  Node.js: ${process.version}`);
  console.log(`  Python3: ${pyStatus}`);
  console.log(`  Git:     ${gitStatus}`);

  const dirs = [
    ["Antigravity plugins", path.join(home, ".gemini", "config", "plugins")],
    ["Global agents", path.join(home, ".agents", "skills")],
    ["Claude Code", path.join(home, ".claude")],
    ["OpenAI Codex", path.join(home, ".codex")],
  ];
  for (const [label, dir] of dirs) {
    console.log(`  ${label}: ${fs.existsSync(dir) ? "found" : "not found"} (${dir})`);
  }

  const pluginsDir = path.join(home, ".gemini", "config", "plugins");
  console.log("  Optional Companion Plugins:");
  for (const name of ALL_COMPANIONS) {
    const present = fs.existsSync(path.join(pluginsDir, name));
    console.log(`    - ${name}: ${present ? "installed" : "not installed (using built-in fallback)"}`);
  }
}

function runSetup(extraArgs) {
  const dryRun = extraArgs.includes("--dry-run");
  const home = getHomeDir();
  const pluginsDir = path.join(home, ".gemini", "config", "plugins");

  const hasGitNexus = spawnSync("npx", ["--no-install", "gitnexus", "--version"], { encoding: "utf-8" }).status === 0;
  if (hasGitNexus) {
    console.log("gitnexus: already available");
  } else if (dryRun) {
    console.log("[dry-run] Would install gitnexus globally: npm install -g gitnexus");
  } else {
    console.log("Installing gitnexus globally via npm...");
    const res = spawnSync("npm", ["install", "-g", "gitnexus"], { stdio: "inherit" });
    if (res.status !== 0) {
      console.error("Warning: failed to install gitnexus globally; GenZ will use rg fallback.");
    }
  }

  console.log("Antigravity Marketplace companions:");
  for (const name of MARKETPLACE_COMPANIONS) {
    const present = fs.existsSync(path.join(pluginsDir, name));
    console.log(`  - ${name}: ${present ? "installed" : "install via Antigravity Plugins Marketplace (optional)"}`);
  }
}

const args = process.argv.slice(2);
const cmd = args[0];

if (!cmd || cmd === "-h" || cmd === "--help" || cmd === "help") {
  printUsage();
  process.exit(0);
}

if (cmd === "install") {
  runInstall(args[1] || "all");
} else if (cmd === "init") {
  runInit(args.slice(1));
} else if (cmd === "setup") {
  runSetup(args.slice(1));
} else if (cmd === "gate") {
  const gateScript = path.join(REPO_DIR, "scripts", "gate.sh");
  const res = spawnSync("bash", [gateScript, args[1] || process.cwd()], { stdio: "inherit" });
  process.exit(res.status ?? 1);
} else if (cmd === "crawl") {
  runPythonScript(path.join("scripts", "doc_crawler.py"), args.slice(1));
} else if (cmd === "learn") {
  runPythonScript(path.join("scripts", "skill_from_url.py"), args.slice(1));
} else if (cmd === "memory") {
  runPythonScript(path.join("scripts", "memory_store.py"), args.slice(1));
} else if (cmd === "doctor") {
  runDoctor();
} else {
  console.error(`Error: unknown command '${cmd}'`);
  printUsage();
  process.exit(1);
}
