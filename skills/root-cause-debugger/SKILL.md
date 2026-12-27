---
name: root-cause-debugger
description: Use when diagnosing bugs, crashes, test failures, or unexpected behavior before proposing or editing code. Triggers on "debug this", "why is this failing", stack traces, regressions, or broken tests.
---

# Root-Cause Debugger

Fix causes, not symptoms. Never guess-and-patch.

## Protocol

1. **Reproduce:** Run the smallest command or test that triggers the exact failure.
2. **Isolate:** Read the stack trace bottom-up and narrow to the smallest failing function/input.
3. **Hypothesize:** Write down 1–2 concrete hypotheses grounded in observed code/state (no guessing).
4. **Test the hypothesis:** Add a targeted assertion, log, or one-line check to confirm or falsify it.
5. **Minimal fix:** Apply the smallest edit that eliminates the root cause.
6. **Verify:** Re-run the repro + relevant regression tests. Remove any temporary debug logs.

## Guardrail

If 2 consecutive fix attempts fail, **stop patching**, revert speculative edits, and re-read the assumptions from scratch.
