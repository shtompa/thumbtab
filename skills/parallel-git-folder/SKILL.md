---
name: parallel-git-folder
description: Use when running risky experiments or multiple AI agents in parallel on the same repository without overwriting each other's files. Triggers on "git worktree", "parallel branch", "separate folder", or concurrent agent tasks.
---

# Parallel Git Folder

> **Iron Law:** `ONE WORKTREE PER PARALLEL OR RISKY TASK — NEVER SHARE ONE DIRTY WORKING TREE.`

## Protocol

1. Check active worktrees: `git worktree list`.
2. Create an isolated branch folder outside the main repo tree:
   ```bash
   git worktree add ../<repo>-<task> -b feat/<task>
   ```
3. Isolate non-Git state too (worktrees only separate tracked files):
   - Different dev-server port per worktree
   - No shared writable local DB or `.env` mutations
   - Link/install deps only if needed
4. Edit and test inside the worktree only.
5. Remove cleanly when merged or dropped: `git worktree remove ../<repo>-<task>`.

## Red Flags — STOP
- Launching 2 editing agents in the same directory on the same files.
- Leaving orphaned worktrees behind after finishing.

## Example
- ✅ `git worktree add ../app-auth -b feat/auth` on port `3001` while main stays on `3000`.
- ❌ Two agents edit `src/routes.ts` in the same folder and overwrite each other.
