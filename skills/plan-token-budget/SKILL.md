---
name: plan-token-budget
description: Use before starting a large, multi-file, or open-ended task to estimate scope and keep token usage lean before context fills up. Triggers on "plan token budget", "large refactor", "multi-file task", or "keep this cheap".
---

# Plan Token Budget

> **Iron Law:** `SET A READ/STEP CAP BEFORE OPENING FILES ON ANY LARGE TASK.`

## Protocol

1. State the exact finish line in 1 sentence (files/tests that must change or pass).
2. Set a read budget upfront:
   - Small fix: ≤ 2 files | Feature/refactor: ≤ 6 files (`repo-mapper` first)
   - Huge task: split into phases; use `session-handoff` between phases.
3. Explicitly list heavy files to skip (lockfiles, builds, logs, generated assets).
4. Route heavy inputs: broad search → `subagent-delegator`, heavy docs → `file-to-markdown`, noisy tests → `shorten-command-output`.
5. Pause and narrow scope if reads hit **2× your budget** without an edit.

## Red Flags — STOP
- Opening 10+ files in a row "just to look around."
- Continuing a bloated session instead of handing off cleanly between phases.

## Example
- ✅ "Cap: 4 files (`auth.ts`, `session.ts`, `middleware.ts`, `auth.test.ts`); skip `dist/`."
- ❌ Read the entire `src/` folder before deciding what the task needs.
