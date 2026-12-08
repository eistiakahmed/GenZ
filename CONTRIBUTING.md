# Contributing to GenZ

Thank you for contributing to **GenZ**! Anyone can extend GenZ with new skills, workflows, or CLI improvements.

---

## How to Contribute

1. **Fork & Clone**
   ```bash
   git clone https://github.com/<your-username>/GenZ.git
   cd GenZ
   ```
2. **Create a Feature Branch**
   ```bash
   git checkout -b feat/your-skill-or-fix
   ```
3. **Make Your Changes**
   - Keep changes minimal, well-typed, and free of external runtime dependencies.
   - Follow the invariants in [`AGENTS.md`](AGENTS.md).

---

## Adding a New Skill

1. Create a directory under `skills/<skill-name>/SKILL.md` with YAML frontmatter:
   ```markdown
   ---
   name: your-skill-name
   description: Clear 1-2 sentence description of when and how an agent should use this skill.
   ---

   # Your Skill Name
   ...
   ```
2. Add the new skill to the **Auto-Skill Routing** table in [`skills/genz/SKILL.md`](skills/genz/SKILL.md) so agents automatically route to it without manual `/skill-name` commands.
3. Update [`README.md`](README.md) if you add a new CLI command or top-level capability.

---

## Running Tests Before Opening a PR

All tests must pass locally (and in GitHub Actions CI):

```bash
# Validate JSON manifests
jq empty plugin.json && jq empty package.json

# Syntax-check shell & Python files
bash -n scripts/install.sh
python3 -m py_compile scripts/memory_store.py workflows/genz_pipeline.py

# Run Node CLI & Python unit tests
node --test tests/test_cli.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

---

## Pull Request Checklist

- [ ] Node CLI tests (`tests/test_cli.mjs`) pass
- [ ] Python unit tests (`tests/test_memory_store.py`) pass
- [ ] `plugin.json` and `package.json` are valid JSON
- [ ] Documentation (`README.md` / `docs/features/genz.md`) updated if behavior changed
- [ ] Commit messages follow semantic format (`feat(...)`, `fix(...)`, `docs(...)`)
