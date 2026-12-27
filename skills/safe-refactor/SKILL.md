---
name: safe-refactor
description: Use when restructuring, renaming, splitting, or modernizing existing code across one or more files without changing external behavior. Triggers on "refactor", "clean up", "split this module", or "rename safely".
---

# Safe Refactor

> **Iron Law:** `ONE VERIFIED SLICE AT A TIME — NEVER MIX REFACTORS WITH BEHAVIOR CHANGES.`

## Protocol

1. **Map callers first:** Find all imports, references, and public exports.
2. **Confirm baseline:** Run existing tests/typecheck **before** editing so failures aren't misattributed.
3. **Slice:** Split into tiny independent steps (extract helper → switch callers → delete dead code).
4. **Step & verify:** Edit one slice → run typecheck/tests → confirm `exit 0` before starting the next slice.
5. **Diff check:** Confirm zero unintended behavior edits or orphaned imports.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "I'll fix this bug while refactoring" | Mixing both makes regressions impossible to isolate. |
| "Run tests at the very end" | Failures across 10 files take 5× longer to untangle. |

## Red Flags — STOP
- Changing return values, defaults, or edge-case behavior during a refactor.
- Editing 5+ files before running a single check.

## Example
- ✅ Baseline green → extract `parseDate` → test green → switch 3 callers → test green → remove old code.
- ❌ Rewrite 6 modules at once, change date parsing rules, and debug 14 failing tests afterward.
