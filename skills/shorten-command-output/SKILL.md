---
name: shorten-command-output
description: Use when running noisy shell commands (tests, builds, linters, git status, logs) to prevent huge outputs from flooding the context window. Triggers on "shorten output", "compress output", "save tokens on tests", or long terminal logs.
---

# Shorten Command Output

Keep raw terminal noise out of context. Surface exit code, summary counts, and failing/relevant lines only.

## Protocol

1. Wrap noisy commands with the bundled helper inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/compact_run.py --max-lines 40 -- <command> [args...]
   ```
   Examples:
   - `python3 <skill-dir>/scripts/compact_run.py -- pytest -q`
   - `python3 <skill-dir>/scripts/compact_run.py -- npm test`
   - `python3 <skill-dir>/scripts/compact_run.py -- git status`
2. If exit code is `0`, accept the compact summary and move on. Do **not** re-run verbosely.
3. If exit code is non-zero and the error needs more lines, re-run with `--max-lines 120` or filter specifically for the failing file/test.

## Rules

- Prefer quiet flags (`-q`, `--silent`, `--stat`, `--oneline`) when supported.
- Never dump raw `node_modules`, lockfile diffs, or full build logs into context.
