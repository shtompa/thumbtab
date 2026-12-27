---
name: tests-first
description: Use when implementing new features, bug fixes, or logic changes with tests using a strict Red-Green-Refactor loop. Triggers on "tests first", "TDD", "write tests first", "test-driven", or fixing a bug with a regression test.
---

# Tests First

> **Iron Law:** `NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST.`

Exceptions only when the user agrees (throwaway prototypes, generated files, pure config).

## Protocol

1. **Red:** Write one minimal test for the required behavior (including 1 key edge case or failure mode).
2. **Verify Red:** Run it and confirm it fails **for the right reason** (missing behavior — not a syntax or import typo).
3. **Green:** Write the smallest implementation needed to pass that test.
4. **Verify Green:** Re-run the test and confirm `exit 0`.
5. **Refactor:** Remove duplication only while green, then run the broader relevant suite once.

Wrote production code before the test? Delete it and start from the test — do not keep it "as reference."

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "I'll write tests right after" | Tests written after always pass and rarely catch wrong behavior. |
| "Too simple to test first" | Simple tests take 20 seconds and prevent dumb regressions. |
| "Just mock everything" | Heavy mocks test your mock, not the real contract. |

## Red Flags — STOP
- Opening a production file before a test exists and fails.
- Weakening or deleting an assertion to turn red to green.
- Skipping the Red run because "I know it fails."

## Example
- ✅ Test asserts `retry(fn, 3)` calls real `fn` 3 times and returns value → fails → implement → passes.
- ❌ Mock `retry` with `jest.fn()`, assert it was called once, declare coverage done.
