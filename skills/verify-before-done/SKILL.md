---
name: verify-before-done
description: Use before claiming any code change, bug fix, or refactor is complete, fixed, or passing. Triggers on finishing tasks, "is it fixed", "verify", or preparing a final status report.
---

# Verify Before Done

> **Iron Law:** `NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE.`

Don't skip when changes are small, familiar, or reported "done" by a sub-agent.

## Protocol

1. **Identify** the exact command(s) proving the claim (tests, typecheck, linter, build, or repro script).
2. **Run** the full command **after** your final edit.
3. **Read** the actual exit code, failure count, and output summary.
4. **Verify** the output genuinely proves the claim — linter ≠ compiler, partial check ≠ full suite.
5. **Report** exact results only; if no automated check exists, run a minimal manual smoke test and list gaps.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "Should work now" | Confidence is not evidence — run it. |
| "I ran tests before the tiny typo fix" | Run fresh checks after the **final** edit. |
| "Sub-agent said it passed" | Verify independently with command output / diff. |
| "Linter passed so build is fine" | Linters don't catch type or runtime breaks. |

## Red Flags — STOP
- Typing `"should"`, `"probably"`, `"seems to"`, or `"looks good"` before running checks.
- Declaring `"Done!"` or committing before reading exit code `0`.

## Output Format & Example
```text
Verified:
- `<command>` -> exit 0 (<short summary line>)
Not verified:
- <anything skipped and why>
```
- ✅ Ran `npm test` → `exit 0 (34 passed, 0 failed)` → "All tests pass."
- ❌ Edited one line and replied "Fixed, tests should pass now."
