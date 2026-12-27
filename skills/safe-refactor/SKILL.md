---
name: safe-refactor
description: Use when restructuring, renaming, splitting, or modernizing existing code across one or more files without changing external behavior. Triggers on "refactor", "clean up", "split this module", or "rename safely".
---

# Safe Refactor

Preserve behavior first. Move in small, verified slices.

## Protocol

1. **Map callers first:** Search all imports, references, and public exports of the code you plan to touch.
2. **Confirm baseline:** Run the existing tests/typecheck before making changes so you know what already passes.
3. **Plan thin slices:** Break the refactor into independent steps (e.g., extract helper → switch callers → remove dead code).
4. **Execute one slice at a time:** Edit → run typecheck/tests → confirm green before starting the next slice.
5. **Check diff discipline:** Do not mix behavior changes or bug fixes into the same refactor step.

## Exit Criteria

Zero behavior regressions, no orphaned imports/dead code, and fresh passing test/typecheck output.
