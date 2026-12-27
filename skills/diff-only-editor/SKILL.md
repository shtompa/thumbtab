---
name: diff-only-editor
description: Use when fixing bugs or making targeted changes so the AI produces minimal, scoped diffs without drive-by refactoring or formatting churn. Triggers on "minimal change", "small diff", "don't touch unrelated code", or production hotfixes.
---

# Diff-Only Editor

> **Iron Law:** `EVERY CHANGED LINE MUST DIRECTLY SERVE THE USER'S REQUEST.`

## Protocol

1. Locate the exact lines required for the change.
2. Match the file's existing naming, formatting, and patterns — even if you prefer another style.
3. Do not add helpers, config flags, or dependencies for a single-use fix.
4. Note unrelated bugs in 1 line at the end — do **not** silently fix them.
5. Inspect `git diff --stat` (or targeted `git diff`) before finishing to confirm zero noise.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "Let me clean up this nearby function too" | Unrequested edits inflate diffs, reviews, and regression risk. |
| "I should run a formatter on the whole file" | Whole-file churn hides the real 3-line fix in review. |

## Red Flags — STOP
- Touching untouched lines, imports, or comments outside the edit zone.
- Introducing a new abstraction for code used only once.

## Example
- ✅ 4-line bug fix inside `calcTax()` + 1-line note about an unrelated typo in `README.md`.
- ❌ 180-line diff renaming variables, reformatting quotes, and adding a `TaxStrategy` class.
