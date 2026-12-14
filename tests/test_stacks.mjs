import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(__dirname, "..");

const EXPECTED_SKILLS = [
  "genz",
  "brain-interview",
  "brain-project-sync",
  "brain-safety-plan",
  "brain-mentor",
  "brain-fde",
  "brain-architect-system",
  "brain-design",
  "brain-backend",
  "brain-sql",
  "brain-fullstack",
  "brain-devops",
  "brain-security",
  "brain-debug",
  "brain-testing",
  "brain-performance",
  "brain-ai",
  "brain-git",
  "brain-memory",
  "brain-skill-maker",
];

const EXPECTED_STACKS = [
  "mern-nextjs.md",
  "python-ai.md",
  "flutter-mobile.md",
  "laravel-dotnet-rust.md",
  "devops-saas.md",
  "fde-delivery.md",
];

const EXPECTED_AGENTS = [
  "brain-architect.md",
  "brain-implementer.md",
  "brain-reviewer.md",
  "brain-business-analyst.md",
  "brain-designer.md",
  "brain-db-engineer.md",
  "brain-qa-tester.md",
  "brain-security.md",
  "brain-devops.md",
  "brain-performance.md",
];

test("All GenZ skills exist with valid YAML frontmatter", () => {
  for (const name of EXPECTED_SKILLS) {
    const file = path.join(REPO, "skills", name, "SKILL.md");
    assert.ok(fs.existsSync(file), `Missing ${file}`);
    const content = fs.readFileSync(file, "utf-8");
    assert.match(content, /^---\r?\nname:\s*\S+/m, `Missing frontmatter name in ${name}`);
    assert.match(content, /^description:\s*.+/m, `Missing frontmatter description in ${name}`);
  }
});

test("All progressive-disclosure stack playbooks exist and are routed in genz/SKILL.md", () => {
  const router = fs.readFileSync(path.join(REPO, "skills", "genz", "SKILL.md"), "utf-8");
  for (const stackFile of EXPECTED_STACKS) {
    const fullPath = path.join(REPO, "references", "stacks", stackFile);
    assert.ok(fs.existsSync(fullPath), `Missing stack playbook ${stackFile}`);
    assert.ok(fs.readFileSync(fullPath, "utf-8").trim().length > 50, `Empty playbook ${stackFile}`);
    assert.ok(router.includes(`references/stacks/${stackFile}`), `Router missing ${stackFile}`);
  }
});

test("All 10 specialized subagent definitions exist with valid YAML frontmatter", () => {
  for (const agentFile of EXPECTED_AGENTS) {
    const fullPath = path.join(REPO, "agents", agentFile);
    assert.ok(fs.existsSync(fullPath), `Missing agent ${agentFile}`);
    const content = fs.readFileSync(fullPath, "utf-8");
    assert.match(content, /^---\r?\nname:\s*\S+/m, `Missing frontmatter name in ${agentFile}`);
    assert.match(content, /^description:\s*.+/m, `Missing frontmatter description in ${agentFile}`);
  }
});

test("README.md contains zero em-dashes or en-dashes", () => {
  const readme = fs.readFileSync(path.join(REPO, "README.md"), "utf-8");
  assert.ok(!readme.includes("\u2014"), "README.md must not contain em-dash (U+2014)");
  assert.ok(!readme.includes("\u2013"), "README.md must not contain en-dash (U+2013)");
});

test("All entrypoints route all 20 built-in skills and rules/AGENTS.md stays compact", () => {
  const entrypoints = [
    path.join("rules", "AGENTS.md"),
    "AGENTS.md",
    "CLAUDE.md",
    path.join(".cursor", "rules", "genz.mdc"),
    path.join("skills", "genz", "SKILL.md"),
  ];
  for (const rel of entrypoints) {
    const text = fs.readFileSync(path.join(REPO, rel), "utf-8");
    for (const skill of EXPECTED_SKILLS) {
      assert.ok(text.includes(skill), `${rel} is missing built-in skill ${skill}`);
    }
  }
  const rulesSize = fs.statSync(path.join(REPO, "rules", "AGENTS.md")).size;
  assert.ok(rulesSize < 2200, `rules/AGENTS.md exceeded 2200 bytes (${rulesSize})`);
});
