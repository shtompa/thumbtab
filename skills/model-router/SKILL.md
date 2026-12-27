---
name: model-router
description: Use when planning multi-step work or delegating subtasks across models/sub-agents to reduce cost and latency without losing quality. Triggers on "save cost", "which model", "delegate subtask", or batching work.
---

# Model Router

> **Iron Law:** `MATCH MODEL TIER TO TASK DIFFICULTY — VERIFY DELEGATED OUTPUT INDEPENDENTLY.`

## Routing Matrix

| Task Type | Tier | Examples |
| :--- | :--- | :--- |
| Mechanical / high-volume | Small / fast | Search, log scans, boilerplate, formatting, summaries |
| Standard coding | Mid-tier | Clear specs, unit tests, single-module edits |
| Hard reasoning | Top-tier | Architecture, subtle bugs, security, ambiguous refactors |

## Protocol

1. Keep planning, root-cause diagnosis, and final diff review on the strongest model.
2. Offload broad read-only scans and repetitive edits with exact paths, rules, and output caps.
3. Verify delegated work with `verify-before-done` before trusting it.

## Red Flags — STOP
- Burning top-tier tokens on bulk formatting or grep loops.
- Letting a small model guess architecture without clear specs.

## Example
- ✅ Fast model scans 40 files for callers → main model designs the safe fix.
- ❌ Top-tier model reads 40 raw logs inline just to count one error string.
