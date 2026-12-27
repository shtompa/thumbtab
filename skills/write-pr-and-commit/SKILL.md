---
name: write-pr-and-commit
description: Use when drafting commit messages, PR titles, PR descriptions, or release summaries from current git changes. Triggers on "write PR", "commit message", "summarize diff", or "prepare PR".
---

# Write PR and Commit

Generate crisp, factual commit messages and PR descriptions straight from `git diff` — never invent changes.

## Protocol

1. Inspect `git status --short` and `git diff --stat` (plus `git diff --cached` or `git diff main...HEAD` as appropriate).
2. Read only the changed hunks needed to understand *why* the change exists.
3. Produce:
   - **Title:** Conventional Commit style (`feat:`, `fix:`, `refactor:`, `chore:`, `docs:`, `test:`), ≤ 72 chars.
   - **Summary:** 2–4 bullets covering what changed and why.
   - **Risk / Impact:** Note breaking changes, migrations, or env vars (or "None").
   - **Verification:** Exact commands run and their real results (if not run, say "Not run").
4. Exclude formatting noise and keep the PR body scannable in under 20 seconds.
