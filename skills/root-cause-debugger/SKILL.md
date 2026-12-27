---
name: root-cause-debugger
description: Use when diagnosing bugs, crashes, test failures, or unexpected behavior before proposing or editing code. Triggers on "debug this", "why is this failing", stack traces, regressions, or broken tests.
---

# Root-Cause Debugger

> **Iron Law:** `NO FIXES WITHOUT ROOT-CAUSE INVESTIGATION FIRST.`

Never skip diagnosis — even when the bug looks obvious or urgent.

## Protocol

1. **Reproduce:** Run the smallest command or test that triggers the exact failure.
2. **Isolate:** Read the full stack trace bottom-up and check `git diff` for recent changes. For multi-layer flows (UI → API → DB), inspect data entering and leaving each boundary.
3. **Hypothesize:** State 1–2 concrete causes grounded in observed code/state.
4. **Confirm:** Add a targeted assertion, log, or one-line check to prove one hypothesis before editing.
5. **Minimal fix:** Apply the smallest edit that removes the root cause.
6. **Verify:** Re-run the repro + relevant regression tests; remove any temporary debug logs.

If **2 consecutive fix attempts fail**, stop patching, revert speculative edits, and re-check assumptions from scratch.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "It's obviously just a null check" | Silencing symptoms hides the real bug source. |
| "I'm in a hurry, try this quick patch" | Guessing guarantees rework and takes longer. |
| "Fix #2 almost worked — try #3" | Two failures mean your mental model is wrong. |

## Red Flags — STOP
- Editing source files before reproducing the failure.
- Chaining 2+ speculative edits in one pass.
- Saying "this should fix it" without proving the failing boundary.

## Example
- ✅ Check `req.body` vs parser output → find mismatched key → fix producer → repro passes.
- ❌ Add `obj?.user?.id || ""` to silence a `TypeError` without checking why `user` is missing.
