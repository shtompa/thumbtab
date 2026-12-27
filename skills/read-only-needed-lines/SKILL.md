---
name: read-only-needed-lines
description: Use when exploring codebases or inspecting large files to cut unnecessary input tokens and avoid context pollution. Triggers on "read only what's needed", "avoid large reads", or multi-file codebase investigation.
---

# Read Only Needed Lines

Treat the context window like scarce RAM. Never read whole files blindly.

## Protocol

1. **Locate before reading:** Use `grep`, ripgrep, or symbol search to find exact file paths and line numbers first.
2. **Bounded reads only:** Request targeted line ranges (typically 40–150 lines around the hit), never full 1,000+ line files unless editing the whole file.
3. **Auto-skip noise:** Never read unless explicitly asked:
   - Lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `uv.lock`, `Cargo.lock`)
   - Build/bundle outputs (`dist/`, `build/`, `.next/`, `*.min.js`, `*.map`)
   - Large generated data/snapshots/CSV/JSON dumps
4. **No re-reads:** Don't re-read a file section that is already in context and unchanged.
5. **Stop early:** Once you have the exact contract, caller, or bug location, stop exploring and act.
