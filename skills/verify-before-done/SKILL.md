---
name: verify-before-done
description: Use before claiming any code change, bug fix, or refactor is complete, fixed, or passing. Triggers on finishing tasks, "is it fixed", "verify", or preparing a final status report.
---

# Verify Before Done

No claim without fresh command output. Never say "should work" or "looks good."

## Protocol

1. Identify the exact verification command(s) for what changed (unit tests, typecheck, linter, build, or targeted repro script).
2. Run them **after** your final edit.
3. Inspect the actual exit code and output summary.
4. Only claim success if every relevant check exited `0`.
5. If no automated check exists, run the smallest manual smoke test possible and explicitly state what was and was not verified.

## Output Format

```text
Verified:
- `<command>` -> exit 0 (<short summary line>)
Not verified:
- <anything skipped and why>
```
