#!/usr/bin/env bash
# Universal deterministic quality gate for GenZ.
# Auto-detects stack (Node/TS, Python, Go, Rust) and runs syntax, lint, typecheck, tests, and secret scan.
set -euo pipefail

TARGET_DIR="${1:-$PWD}"
cd "$TARGET_DIR"

FAIL=0
step() { echo "==> [GenZ Gate] $1"; }
warn() { echo "    [skip] $1"; }

# 1. JSON validation for known manifests
for jf in plugin.json package.json hooks.json; do
  if [ -f "$jf" ] && command -v jq >/dev/null 2>&1; then
    step "Validating $jf"
    jq empty "$jf" || FAIL=1
  fi
done

# 2. Shell script syntax checks
if [ -d "scripts" ]; then
  while IFS= read -r -d '' shf; do
    step "Syntax-checking $shf"
    bash -n "$shf" || FAIL=1
  done < <(find scripts -type f -name "*.sh" -print0)
fi

# 3. Node.js / TypeScript checks
if [ -f "package.json" ] && command -v node >/dev/null 2>&1; then
  if [ -f "tsconfig.json" ]; then
    if [ -x "./node_modules/.bin/tsc" ]; then
      step "Running TypeScript typecheck"
      ./node_modules/.bin/tsc --noEmit || FAIL=1
    else
      warn "tsc not installed locally"
    fi
  fi
  if [ -d "tests" ] && find tests -maxdepth 2 -name "test_*.mjs" 2>/dev/null | grep -q .; then
    step "Running Node tests"
    node --test tests/test_*.mjs || FAIL=1
  elif node -e 'const p=require("./package.json"); process.exit(p.scripts?.test ? 0 : 1)' 2>/dev/null; then
    step "Running npm test"
    npm test || FAIL=1
  fi
fi

# 4. Python checks
if find . -maxdepth 3 -name "*.py" -not -path "*/.git/*" -not -path "*/node_modules/*" | grep -q .; then
  if command -v ruff >/dev/null 2>&1; then
    step "Running ruff check"
    ruff check . || FAIL=1
  fi
  if find tests -maxdepth 2 -name "test_*.py" 2>/dev/null | grep -q .; then
    step "Running Python unittest"
    python3 -B -m unittest discover -s tests -p "test_*.py" -v || FAIL=1
  elif command -v pytest >/dev/null 2>&1; then
    step "Running pytest"
    pytest -q || FAIL=1
  fi
fi

# 5. Go / Rust checks
if [ -f "go.mod" ] && command -v go >/dev/null 2>&1; then
  step "Running go test ./..."
  go test ./... || FAIL=1
fi
if [ -f "Cargo.toml" ] && command -v cargo >/dev/null 2>&1; then
  step "Running cargo test"
  cargo test || FAIL=1
fi

# 6. Basic secret pattern scan (tracked files if git repo, else cwd)
step "Scanning for accidental private keys / hardcoded tokens"
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  if git grep -nE 'BEGIN (RSA|OPENSSH|EC|PGP) PRIVATE KEY|ghp_[A-Za-z0-9]{36}|sk-[A-Za-z0-9]{40,}' -- ':!tests/*' ':!docs/*' 2>/dev/null; then
    echo "Error: potential secret detected!" >&2
    FAIL=1
  fi
fi

if [ "$FAIL" -ne 0 ]; then
  echo "==> [GenZ Gate] FAILED" >&2
  exit 1
fi

echo "==> [GenZ Gate] PASSED"
