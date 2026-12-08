#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="${1:-all}"

usage() {
  cat <<EOF
Usage: $(basename "$0") [antigravity|claude|codex|cursor|agents|all]

Installs Coding Brain skills/rules into the selected agent config directory:
  antigravity  Symlink plugin to ~/.gemini/config/plugins/coding-brain
  agents       Symlink skills to ~/.agents/skills/ (cross-agent standard)
  claude       Symlink skills to ~/.claude/skills/
  codex        Symlink skills to ~/.codex/skills/
  cursor       Copy .cursor/rules/coding-brain.mdc into current workspace (.cursor/rules/)
  all          Install antigravity, agents, claude, and codex targets (default)
EOF
}

link_skills() {
  local dest_dir="$1"
  mkdir -p "$dest_dir"
  for skill_dir in "$REPO_DIR"/skills/*; do
    [ -d "$skill_dir" ] || continue
    local name
    name="$(basename "$skill_dir")"
    ln -sfn "$skill_dir" "$dest_dir/$name"
    echo "Linked skill '$name' -> $dest_dir/$name"
  done
}

install_antigravity() {
  mkdir -p "$HOME/.gemini/config/plugins"
  ln -sfn "$REPO_DIR" "$HOME/.gemini/config/plugins/coding-brain"
  echo "Linked Antigravity plugin -> $HOME/.gemini/config/plugins/coding-brain"
}

install_agents() {
  link_skills "$HOME/.agents/skills"
}

install_claude() {
  link_skills "$HOME/.claude/skills"
}

install_codex() {
  link_skills "$HOME/.codex/skills"
}

install_cursor() {
  local dest="$PWD/.cursor/rules"
  mkdir -p "$dest"
  cp "$REPO_DIR/.cursor/rules/coding-brain.mdc" "$dest/coding-brain.mdc"
  echo "Copied Cursor rule -> $dest/coding-brain.mdc"
}

case "$TARGET" in
  antigravity) install_antigravity ;;
  agents)      install_agents ;;
  claude)      install_claude ;;
  codex)       install_codex ;;
  cursor)      install_cursor ;;
  all)
    install_antigravity
    install_agents
    install_claude
    install_codex
    ;;
  -h|--help|help) usage ;;
  *)
    echo "Error: unknown target '$TARGET'" >&2
    usage
    exit 1
    ;;
esac
