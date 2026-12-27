---
name: repo-mapper
description: Use when starting work in an unfamiliar or large repository to understand its structure and symbol layout without reading whole source files. Triggers on "map this repo", "where does X live", "codebase overview", or exploring multiple files.
---

# Repo Mapper

> **Iron Law:** `MAP SYMBOLS FIRST — NEVER READ WHOLE FILES JUST TO FIND WHERE CODE LIVES.`

## Protocol

1. Run the mapper inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/repo_map.py [path] --max-files 80
   ```
   Filter languages with `--ext .py,.ts,.tsx,.js,.go,.rs` on large monorepos.
2. Pick the exact **1–3 files** tied to the task.
3. Open only targeted line ranges in those files (pair with `read-only-needed-lines`).
4. Summarize the subsystem in 5–10 lines: entry point, core modules, data flow, edit target.

## Red Flags — STOP
- Reading 5+ source files end-to-end just to discover file names.
- Scanning `node_modules`, `dist`, `build`, or `.next` (already ignored by the script).

## Example
- ✅ `repo_map.py src --ext .ts` → spots `auth/verify.ts: verifyToken` → reads lines 20–65 only.
- ❌ Open 8 full files hunting for where tokens are verified.
