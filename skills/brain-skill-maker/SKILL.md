---
name: brain-skill-maker
description: Auto New Skill Maker & Documentation Crawler skill for GenZ. Crawls multi-page documentation sites, distills learned patterns into valid SKILL.md files, and registers them in GenZ auto-routing.
---

# Brain Skill Maker & Docs Crawler

Use this skill when the user shares a documentation URL, wants to learn a new library/framework, or wants to turn a repeated workflow into a reusable GenZ skill.

## Workflow
1. **Crawl Documentation (Multi-Page, SSRF-Safe)**:
   ```bash
   python3 ~/.gemini/config/plugins/genz/scripts/doc_crawler.py <docs-url> \
     --name <skill-slug> \
     --max-pages 10 \
     --max-depth 2 \
     --out-dir <genz-repo-dir> \
     --register
   ```
   Or via `npx`:
   ```bash
   npx -y @eistiakahmed/genz crawl <docs-url> --name <skill-slug> --max-pages 10 --register
   ```
2. **Refine Into High-Signal Rules**:
   - Inspect the generated `skills/<skill-slug>/SKILL.md`, distill raw excerpts into crisp **When to Use**, **Core Rules**, **Anti-Patterns**, and **Verification** sections.
3. **Verify & Register**:
   - Confirm YAML frontmatter (`name`, `description`) is valid, ensure the skill is listed in `skills/genz/SKILL.md` (and `rules/AGENTS.md` if high-frequency), and run `./scripts/gate.sh`.
