---
name: brain-debug
description: Systematic Root-Cause Debugging, TDD & Code Review skill for GenZ. Enforces reproduce-first debugging, failing regression tests, minimal-diff fixes, and post-edit verification.
---

# Brain Debug, TDD & Code Review

Use this skill for any bug, failing test, production incident, or pre-landing code review.

## 1. Systematic Debugging (Iron Law: No Fixes Without Root Cause)
1. **Reproduce**: Capture the exact failing command, input, stack trace, or HTTP response.
2. **Isolate & Trace**: Read the failing code and trace callers/data flow (`gitnexus` or `rg`) to find the *root cause*, not just the symptom.
3. **Write a Failing Regression Test**: Prove the bug fails before changing production code.
4. **Fix Once in Shared Code**: Apply the smallest complete fix at the root cause without breaking callers or error handling.
5. **Verify & Document**: Run `./scripts/gate.sh` (or targeted + full suite) after the final edit, and record non-obvious root causes in `docs/issues/` and `.genz/memory.json`.

## 2. Pre-Landing Code Review
- Check every changed line for boundary validation, silent `catch` blocks, race conditions, N+1 queries, dead code, and unrequested abstractions (`ponytail` discipline).
- Verify tests actually ran *after* the last edit.
