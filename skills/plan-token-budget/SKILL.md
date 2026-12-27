---
name: plan-token-budget
description: Use before starting a large, multi-file, or open-ended task to estimate scope and keep token usage lean before context fills up. Triggers on "plan token budget", "large refactor", "multi-file task", or "keep this cheap".
---

# Plan Token Budget

Prevent runaway context *before* reading a single file.

## Protocol

1. **Define the exact finish line** in 1 sentence (what files/tests must change or pass).
2. **Cap exploration upfront:**
   - Small fix: ≤ 2 files read
   - Feature/refactor: ≤ 6 files read (use `repo-mapper` first if unsure)
   - Huge task: split into phases and finish Phase 1 cleanly, then use `session-handoff`.
3. **List heavy files to skip** (lockfiles, builds, raw logs, generated assets).
4. **Decide what to offload:** push broad searches to `subagent-delegator`, heavy docs to `file-to-markdown`, and noisy tests to `shorten-command-output`.
5. **Re-check halfway:** If you've read more than 2× your budget without editing code, pause and narrow the search.
