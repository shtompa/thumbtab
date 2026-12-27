---
name: ask-before-coding
description: Use when a feature request or task prompt is vague, ambiguous, or has major architectural trade-offs before writing any code. Triggers on "grill me", "clarify requirements", "ask before coding", or underspecified tasks.
---

# Ask Before Coding

> **Iron Law:** `NO IMPLEMENTATION EDITS UNTIL AMBIGUOUS REQUIREMENTS ARE ANSWERED.`

## Protocol

1. **Pause editing.** Read the minimum repo files needed so you never ask what the code already answers.
2. **Ask 3–5 sharp questions** covering only true unknowns:
   - Scope (what is explicitly *out* of scope?)
   - Edge cases and error behavior
   - Data shape, API contract, or persistence
   - Constraints (perf, compatibility, existing libraries)
3. **Include a default pick** for each question so the user can approve in one reply.
4. **Confirm** the agreed spec in 5–8 bullets, then begin coding.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "I'll guess and iterate later" | Wrong assumptions cause full rewrites and wasted tokens. |
| "Asking feels slow" | 1 clarifying turn beats 10 fix-up turns. |
| "Let me ask 15 questions just in case" | Over-asking wastes attention — stick to real blockers. |

## Red Flags — STOP
- Starting to write code while guessing auth, schema, or error behavior.
- Asking a question already answered in `package.json`, types, or README.

## Example
- ✅ "Should deleted items be soft-deleted (`deletedAt`) or purged? Default: soft-delete to match `users`."
- ❌ Silently add hard `DELETE`, build UI around it, then rewrite when audit history was expected.
