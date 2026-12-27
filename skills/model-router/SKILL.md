---
name: model-router
description: Use when planning multi-step work or delegating subtasks across models/sub-agents to reduce cost and latency without losing quality. Triggers on "save cost", "which model", "delegate subtask", or batching work.
---

# Model Router

Match model strength to task difficulty instead of burning top-tier reasoning tokens on mechanical work.

## Routing Matrix

| Task Type | Model Tier | Examples |
| :--- | :--- | :--- |
| Mechanical / high-volume | Small / fast | File search, log scanning, boilerplate, formatting, doc summaries |
| Standard coding | Mid-tier | Implementing clear specs, unit tests, single-module edits |
| Hard reasoning | Top-tier | Architecture, subtle bugs, security audits, ambiguous refactors |

## Rules

1. Keep planning, root-cause diagnosis, and final diff review on the strongest model.
2. Offload broad read-only searches and repetitive edits to cheaper sub-agents with a crisp exit condition.
3. Pass exact file paths, constraints, and expected output format so cheap models don't waste turns guessing.
4. Verify delegated work with `verify-before-done` before accepting it.
