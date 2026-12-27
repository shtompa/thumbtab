---
name: write-pr-and-commit
description: Use when drafting commit messages, PR titles, PR descriptions, or release summaries from current git changes. Triggers on "write PR", "commit message", "summarize diff", or "prepare PR".
---

# Write PR and Commit

> **Iron Law:** `GROUND EVERY WORD IN GIT DIFF — NEVER INVENT CHANGES OR UNRUN CHECKS.`

## Protocol

1. Run `git status --short` and `git diff --stat` (plus `--cached` or `main...HEAD` as needed).
2. Read only the changed hunks needed to capture *why* the change exists.
3. Write:
   - **Title:** Conventional Commit (`feat:`, `fix:`, `refactor:`, `chore:`, `docs:`, `test:`), ≤ 72 chars.
   - **Summary:** 2–4 crisp bullets (what changed + why).
   - **Risk / Impact:** breaking changes, migrations, env vars (or `None`).
   - **Verification:** exact commands + real results (or `Not run`).
4. Skip formatting noise; keep the PR scannable in under 20 seconds.

## Red Flags — STOP
- Claiming `"All tests pass"` when no test command ran in this session.
- Writing a vague title like `"update files"` or `"misc fixes"`.

## Example
- ✅ `fix(image): prevent sips from upscaling small images` + exact test output (`70B -> 70B`).
- ❌ `improve image script performance and reliability` with invented metrics.
