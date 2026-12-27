---
name: scratchpad-memory
description: Use during long, multi-step tasks (4+ steps or multi-file refactors) to persist working state outside chat history and prevent attention drift. Triggers on long tasks, "keep track of progress", or complex debugging.
---

# Scratchpad Memory

> **Iron Law:** `PERSIST STATE TO DISK ON 4+ STEP TASKS — DON'T TRUST FADING CHAT HISTORY.`

## Protocol

1. Create a temporary `NOTES.md` (≤ 50 lines; never commit unless asked).
2. Keep exactly 4 compact sections:
   - **Goal** (1 line)
   - **Plan** (checkboxes, 3–8 steps)
   - **Key Findings** (`file:line` facts, decisions, ruled-out hypotheses)
   - **Next Action** (1 concrete step)
3. Update `NOTES.md` after each milestone or discovery.
4. After compaction or resuming, read `NOTES.md` first instead of re-exploring.
5. Delete `NOTES.md` (or convert via `session-handoff`) when finished.

## Red Flags — STOP
- Re-running the same search because an earlier finding scrolled out of focus.
- Letting `NOTES.md` balloon into a raw diary.

## Example
- ✅ Update `- [x] Mapped 3 callers (auth.ts:12, api.ts:44, test.ts:9)` after Step 2.
- ❌ Keep 12 file paths only in chat memory across 25 tool calls.
