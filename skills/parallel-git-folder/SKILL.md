---
name: parallel-git-folder
description: Use when running risky experiments or multiple AI agents in parallel on the same repository without overwriting each other's files. Triggers on "git worktree", "parallel branch", "separate folder", or concurrent agent tasks.
---

# Parallel Git Folder

Give each parallel or risky task its own isolated `git worktree` folder sharing one Git history.

## Protocol

1. Check existing worktrees: `git worktree list`.
2. Create an isolated branch folder outside the main repo tree:
   ```bash
   git worktree add ../<repo>-<task> -b feat/<task>
   ```
3. **Avoid shared-state collisions** (worktrees only isolate tracked files):
   - Use a different dev server port per worktree.
   - Avoid sharing writable SQLite/local test databases or `.env` mutations.
   - Install/link dependencies only if the task needs them.
4. Do all edits and tests inside that worktree folder.
5. When merged or abandoned, clean up cleanly:
   ```bash
   git worktree remove ../<repo>-<task>
   ```
