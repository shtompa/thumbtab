---
name: shorten-command-output
description: Use when running noisy shell commands (tests, builds, linters, git status, logs) to prevent huge outputs from flooding the context window. Triggers on "shorten output", "compress output", "save tokens on tests", or long terminal logs.
---

# Shorten Command Output

> **Iron Law:** `COMPRESS NOISY COMMAND OUTPUT — KEEP ONLY EXIT CODE, COUNTS, AND ERRORS.`

## Protocol

1. Wrap noisy commands with the helper inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/compact_run.py --max-lines 40 -- <command> [args...]
   ```
   - Examples: `-- pytest -q`, `-- npm test`, `-- git status`
2. If `exit=0`, accept the compact summary — do **not** re-run verbosely.
3. If non-zero and more context is needed, re-run with `--max-lines 120` or filter to the single failing test/file.
4. Prefer quiet flags (`-q`, `--silent`, `--stat`, `--oneline`) when supported.

## Red Flags — STOP
- Running a full verbose build or test suite directly into context when output exceeds ~40 lines.
- Re-running a passing command without `-q` "just to see all lines."

## Example
- ✅ `compact_run.py -- pytest -q` → `exit=1 lines=26` + shows `AssertionError` cleanly.
- ❌ Print 800 lines of passing test dots before seeing 1 failure at the bottom.
