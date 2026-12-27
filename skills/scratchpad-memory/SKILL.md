---
name: scratchpad-memory
description: Use during long, multi-step tasks (4+ steps or multi-file refactors) to persist working state outside chat history and prevent attention drift. Triggers on long tasks, "keep track of progress", or complex debugging.
---

# Scratchpad Memory

Don't rely on fading chat history for working state. Write a tiny state file on disk and keep it current.

## Protocol

1. At the start of a long task, create `NOTES.md` (or use the project's temp scratchpad — never commit it unless asked).
2. Track only 4 compact sections (keep total ≤ 50 lines):
   - **Goal** (1 line)
   - **Plan** (checkbox list of 3–8 steps)
   - **Key Findings** (exact file:line facts, decisions, failed hypotheses)
   - **Next Action** (1 concrete step)
3. Update `NOTES.md` after each major step or discovery.
4. When resuming or after compaction, read `NOTES.md` first instead of re-exploring the repo.
5. Delete `NOTES.md` (or convert to `HANDOFF.md`) when the task finishes.
