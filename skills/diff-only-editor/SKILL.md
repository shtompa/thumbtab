---
name: diff-only-editor
description: Use when fixing bugs or making targeted changes so the AI produces minimal, scoped diffs without drive-by refactoring or formatting churn. Triggers on "minimal change", "small diff", "don't touch unrelated code", or production hotfixes.
---

# Diff-Only Editor

Change only what the task requires. Smaller diffs are cheaper to generate, safer to ship, and faster to review.

## Rules

1. **No drive-by edits:** Do not rename variables, reformat untouched lines, rewrite comments, or reorganize imports outside the edit zone.
2. **Match local style:** Follow the existing file's conventions even if you prefer a different pattern.
3. **No speculative abstractions:** Do not extract helpers, add config flags, or introduce new dependencies for a one-off fix.
4. **Stay scoped:** If you spot an unrelated bug, mention it in 1 line at the end — do **not** silently fix it.
5. **Check the diff:** Run `git diff --stat` (or targeted `git diff`) before finishing to confirm every changed line serves the request.
