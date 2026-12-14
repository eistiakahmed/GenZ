---
name: brain-git
description: Git, Worktree & Release Engineering skill for GenZ. Covers isolated git worktrees for parallel subagents, atomic conventional commits, safe reverts/rollbacks, PR checklists, and semantic releases.
---

# Brain Git & Release Engineering

Use this skill for branching, parallel subagent isolation, commits, pull requests, rollbacks, and package releases.

## Core Standards
1. **Isolation & Clean Branches**: Create focused feature/fix branches (`feat/...`, `fix/...`, `refactor/...`). For parallel subagents editing the same repo, isolate each worker in a `git worktree` (or branch workspace) and merge cleanly.
2. **Atomic Conventional Commits**: Group related changes into small, reviewable commits (`feat(scope): ...`, `fix(scope): ...`, `docs(scope): ...`, `chore(release): ...`) so any single change can be reverted safely.
3. **Safe Rollbacks & Zero Destructive Force-Pushes**: Never `git push --force` to `main`/`master` or discard uncommitted user work (`git reset --hard`) without explicit approval. Prefer `git revert <sha>` on shared branches.
4. **Pre-PR & Release Gate**: Run `./scripts/gate.sh` (and `npm pack --dry-run` for npm packages), verify `git diff` has zero leaked secrets or debug logs, bump semantic versions cleanly (`major.minor.patch`), and include testing evidence in the PR report.
