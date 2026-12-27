---
name: subagent-delegator
description: Use when a task requires heavy read-only exploration, wide codebase searches, or noisy log analysis that would pollute the main conversation context. Triggers on "research in background", "delegate exploration", or multi-directory audits.
---

# Subagent Delegator

> **Iron Law:** `KEEP RAW MULTI-FILE NOISE OUT OF THE MAIN THREAD.`

## Protocol

1. Delegate when scanning 5+ files, digging through large logs, or running independent parallel checks.
2. Give every sub-agent:
   - One crisp question or slice of work
   - Explicit read/write boundary (read-only unless assigned disjoint files)
   - Strict return cap (e.g., `≤ 10-line summary with exact file:line refs`)
3. Synthesize verified facts only — never paste raw sub-agent transcripts to the user.
4. For quick 1–2 file lookups, handle directly instead of spawning a sub-agent.

## Red Flags — STOP
- Dumping 15 raw search hits into the primary reasoning thread.
- Spawning a sub-agent with a vague prompt like "check the repo."

## Example
- ✅ Read-only sub-agent checks all API routes → returns 6-line table with `file:line`.
- ❌ Main thread reads 20 route files inline, triggering context compaction mid-fix.
