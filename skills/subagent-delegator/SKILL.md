---
name: subagent-delegator
description: Use when a task requires heavy read-only exploration, wide codebase searches, or noisy log analysis that would pollute the main conversation context. Triggers on "research in background", "delegate exploration", or multi-directory audits.
---

# Subagent Delegator

Keep the main thread clean for decisions and edits. Push noisy raw reading into isolated sub-agents.

## Protocol

1. Delegate when exploring 5+ files, scanning large logs, or running independent parallel checks.
2. Give each sub-agent:
   - One crisp question or slice of work
   - Explicit read/write boundary (read-only unless assigned disjoint files)
   - Strict return limit (e.g., "Return a ≤ 10-line summary with exact `file:line` references")
3. Do **not** paste raw sub-agent transcripts back into user replies — synthesize only the verified facts.
4. For small, targeted lookups (1–2 files), handle directly instead of spawning a sub-agent.
