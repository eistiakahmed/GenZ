import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO = path.resolve(__dirname, "..");

const EXPECTED_SKILLS = [
  "genz",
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
