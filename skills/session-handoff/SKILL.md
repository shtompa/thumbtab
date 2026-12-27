---
name: session-handoff
description: Use when a chat is getting long, context is degrading, switching to a new session, or handing a task to a cheaper/different model. Triggers on "handoff", "summarize session", "continue in new chat", or "save progress".
---

# Session Handoff

> **Iron Law:** `ONLY VERIFIED FACTS IN ≤ 40 LINES — ZERO CHATTER OR DEAD ENDS.`

## Protocol

Write `HANDOFF.md` (or output inline) with this exact compact template:

```markdown
# Handoff: <Short Title>

## Goal
<1–2 sentences on what "done" looks like>

## Completed
- <verified change + file path>

## Current State
- Branch / commit: <value>
- Checks: <exact command + short result>
- Key files: <comma-separated paths>

## Open Issues / Blockers
- <concise item or "None">

## Next Step
1. <Exact first action>
2. <Exact command to run next>
```

## Red Flags — STOP
- Listing abandoned guesses, tool chatter, or unverified claims as "Completed."
- Exceeding 40 lines when a pointer to a file suffices.

## Example
- ✅ `Checks: pytest tests/auth.py -> exit 0 (8 passed). Next: wire middleware in app.py:34.`
- ❌ Paste 3 pages of narrative summarizing every message sent so far.
