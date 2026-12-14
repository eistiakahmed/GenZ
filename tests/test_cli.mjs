import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CLI = path.resolve(__dirname, "..", "bin", "cli.mjs");

test("CLI --help prints usage and exits 0", () => {
  const res = spawnSync("node", [CLI, "--help"], { encoding: "utf-8" });
  assert.equal(res.status, 0);
  assert.match(res.stdout, /genz - Unified engineering brain/);
});

test("CLI doctor reports Node.js and Python3", () => {
  const res = spawnSync("node", [CLI, "doctor"], { encoding: "utf-8" });
  assert.equal(res.status, 0);
  assert.match(res.stdout, /Node\.js:/);
  assert.match(res.stdout, /Python3:/);
});

test("CLI install all copies plugin and skills into temp HOME", () => {
  const tmpHome = fs.mkdtempSync(path.join(os.tmpdir(), "cb-test-"));
  try {
    const res = spawnSync("node", [CLI, "install", "all"], {
      encoding: "utf-8",
      env: { ...process.env, HOME: tmpHome },
    });
    assert.equal(res.status, 0, res.stderr);
    assert.ok(fs.existsSync(path.join(tmpHome, ".gemini", "config", "plugins", "genz", "plugin.json")));
    assert.ok(fs.existsSync(path.join(tmpHome, ".claude", "skills", "genz", "SKILL.md")));
    assert.ok(fs.existsSync(path.join(tmpHome, ".codex", "skills", "brain-memory", "SKILL.md")));
    assert.ok(fs.existsSync(path.join(tmpHome, ".agents", "skills", "brain-fullstack", "SKILL.md")));
  } finally {
    fs.rmSync(tmpHome, { recursive: true, force: true });
  }
});

test("CLI setup --dry-run reports companion status and exits 0", () => {
  const res = spawnSync("node", [CLI, "setup", "--dry-run"], { encoding: "utf-8" });
  assert.equal(res.status, 0, res.stderr);
  assert.match(res.stdout, /Antigravity Marketplace companions:/);
});

test("CLI learn --help prints usage and exits 0", () => {
  const res = spawnSync("node", [CLI, "learn", "--help"], { encoding: "utf-8" });
  assert.equal(res.status, 0, res.stderr);
  assert.match(res.stdout, /Generate a GenZ SKILL\.md/);
});

test("CLI crawl --help prints usage and exits 0", () => {
  const res = spawnSync("node", [CLI, "crawl", "--help"], { encoding: "utf-8" });
  assert.equal(res.status, 0, res.stderr);
  assert.match(res.stdout, /Crawl multi-page documentation/);
});

test("PreToolUse hook blocks destructive rm -rf / and allows safe commands", () => {
  const hook = path.resolve(__dirname, "..", "scripts", "hooks", "pre_tool.sh");
  const blocked = spawnSync("bash", [hook], {
    input: JSON.stringify({ command: "rm -rf /" }),
    encoding: "utf-8",
  });
  assert.equal(blocked.status, 2);

  const allowed = spawnSync("bash", [hook], {
    input: JSON.stringify({ command: "git status" }),
    encoding: "utf-8",
  });
  assert.equal(allowed.status, 0);
});

test("CLI rejects unknown command and invalid install target", () => {
  const badCmd = spawnSync("node", [CLI, "nope"], { encoding: "utf-8" });
  assert.equal(badCmd.status, 1);
  assert.match(badCmd.stderr, /unknown command/);

  const badTarget = spawnSync("node", [CLI, "install", "invalid-target"], { encoding: "utf-8" });
  assert.equal(badTarget.status, 1);
  assert.match(badTarget.stderr, /unknown install target/);
});
