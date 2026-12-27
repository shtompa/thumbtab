---
name: read-only-needed-lines
description: Use when exploring codebases or inspecting large files to cut unnecessary input tokens and avoid context pollution. Triggers on "read only what's needed", "avoid large reads", or multi-file codebase investigation.
---

# Read Only Needed Lines

> **Iron Law:** `GREP FIRST, READ BOUNDED RANGES, AND SKIP NOISE FILES.`

## Protocol

1. **Locate first:** Use `grep`, ripgrep, or symbol search to get exact paths and line numbers.
2. **Bound reads:** Inspect 40–150 lines around the hit — not whole 1,000+ line files unless rewriting the whole file.
3. **Auto-skip noise** (unless explicitly asked):
   - Lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `uv.lock`, `Cargo.lock`)
   - Build/bundle outputs (`dist/`, `build/`, `.next/`, `*.min.js`, `*.map`)
   - Large generated snapshots/CSV/JSON dumps
4. **No re-reads:** Don't re-open unchanged ranges already in context.
5. **Stop early:** Once you know the contract/caller/bug line, act immediately.

## Red Flags — STOP
- Calling `read_file` without `StartLine`/`EndLine` on a huge file.
- Reading `package-lock.json` or `dist/` bundles to debug app logic.

## Example
- ✅ `grep -n "refreshToken"` → read lines 80–140 of `auth.ts` only.
- ❌ Load all 1,400 lines of `auth.ts` when only 1 helper is relevant.
