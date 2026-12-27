---
name: safe-package-upgrade
description: Use when upgrading npm, pip, Go, Cargo, or other dependencies — especially major versions — to avoid breaking changes and lockfile churn. Triggers on "upgrade package", "bump dependency", "update library", or security patch bumps.
---

# Safe Package Upgrade

> **Iron Law:** `READ THE CHANGELOG AND CHECK ACTUAL USAGE BEFORE BUMPING ANY VERSION.`

## Protocol

1. Record the **current installed version** and **target version** (one major bump at a time).
2. Check release notes / migration guide for **breaking changes** between those versions.
3. Search the repo for every import/usage and flag which breaking changes actually hit your code.
4. Apply the bump + only needed migration edits (prefer official codemods).
5. Run install, typecheck, build, and tests; fix regressions immediately.
6. Verify lockfile diff only touches the intended package tree and note peer-dep conflicts.

## Red Flags — STOP
- Running a blanket `upgrade-all` across 20 packages at once.
- Changing version pins without reading major-version migration notes.

## Example
- ✅ Check `react-router` v6→v7 breaking changes → run codemod → build & tests exit 0.
- ❌ Edit `package.json` to `"latest"`, run `npm install`, then whack-a-mole 18 errors.
