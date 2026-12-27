---
name: tests-first
description: Use when implementing new features, bug fixes, or logic changes with tests using a strict Red-Green-Refactor loop. Triggers on "tests first", "TDD", "write tests first", "test-driven", or fixing a bug with a regression test.
---

# Tests First

Never write happy-path-only tests after the fact. Drive behavior with a failing test first.

## Protocol

1. **Red:** Write the smallest test expressing the required behavior (including 1 key edge case or failure mode).
2. **Verify failure:** Run the test and confirm it fails **for the right reason** (not a syntax or import typo).
3. **Green:** Write the minimal implementation code needed to pass the test.
4. **Verify pass:** Re-run the targeted test and confirm it exits `0`.
5. **Refactor:** Clean up duplication only while tests stay green, then run the broader relevant suite once.

## Rules

- Test observable behavior and contracts, not private implementation details.
- Never delete or weaken an existing assertion just to make a run pass.
