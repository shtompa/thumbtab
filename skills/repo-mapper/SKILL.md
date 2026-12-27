---
name: repo-mapper
description: Use when starting work in an unfamiliar or large repository to understand its structure and symbol layout without reading whole source files. Triggers on "map this repo", "where does X live", "codebase overview", or exploring multiple files.
---

# Repo Mapper

Build a compact structural map of files and top-level symbols before opening full files.

## Protocol

1. Run the bundled mapper inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/repo_map.py [path] --max-files 80
   ```
   Use `--ext .py,.ts,.tsx,.js,.go,.rs` to filter languages if the repo is large.
2. Scan the output to identify the **exact 1–3 files** relevant to the task.
3. Open only the targeted line ranges in those files (pair with `read-only-needed-lines`).
4. Skip reading generated directories (`node_modules`, `dist`, `build`, `.next`, `vendor`, `.git`) — the script already ignores them.

## Output Guideline

Summarize the relevant subsystem in 5–10 lines: entry point, core modules, data flow, and where to make the edit.
