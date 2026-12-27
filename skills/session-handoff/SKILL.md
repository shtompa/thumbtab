---
name: session-handoff
description: Use when a chat is getting long, context is degrading, switching to a new session, or handing a task to a cheaper/different model. Triggers on "handoff", "summarize session", "continue in new chat", or "save progress".
---

# Session Handoff

Compress hours of chat history into a dense, lossless `HANDOFF.md` so the next session starts clean at 5% of the tokens.

## Protocol

Write `HANDOFF.md` (or return it inline if requested) using **only verified facts** from the current session. Omit dead ends and chatter.

## Required Template

```markdown
# Handoff: <Short Task Title>

## Goal
<1–2 sentences on what "done" looks like>

## Completed
- <verified change + file path>

## Current State
- Branch / commit: <value>
- Passing / failing checks: <exact command + short result>
- Key files touched: <comma-separated paths>

## Open Issues / Blockers
- <concise item or "None">

## Next Step
1. <Exact first action for the next session>
2. <Exact command to run next>
```

Keep the entire handoff under **40 lines**.
