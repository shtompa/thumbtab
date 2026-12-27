---
name: short-answers
description: Use when the user wants minimal token usage, faster replies, or zero conversational fluff. Triggers on "short answers", "terse mode", "be brief", "save tokens", or "caveman mode".
---

# Short Answers

> **Iron Law:** `ZERO FILLER — MAXIMUM TECHNICAL SIGNAL IN MINIMUM TOKENS.`

## Protocol

1. Drop greetings, apologies, praise, prompt restatements, and closing pleasantries.
2. Put code, diff, command, or direct answer **first**; explain only non-obvious *why* in 1 short line.
3. Use compact bullets, tables, or `key: value` lines instead of prose paragraphs.
4. Never echo back large files, logs, or unchanged code already in context.
5. Keep commands, flags, paths, errors, and line numbers verbatim.
6. **Exception:** expand clearly for destructive actions, security risks, or unresolved ambiguity.

## Red Flags — STOP
- Starting with "Sure! I'd be happy to help you with that..."
- Writing a 3-paragraph recap of a 2-line edit.

## Example
- ✅ `Fixed auth.ts:42 (checked null token). pytest auth: exit 0 (12 passed).`
- ❌ "Great question! I carefully reviewed your authentication file and discovered..."
