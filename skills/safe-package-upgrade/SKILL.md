---
name: safe-package-upgrade
description: Use when upgrading npm, pip, Go, Cargo, or other dependencies — especially major versions — to avoid breaking changes and lockfile churn. Triggers on "upgrade package", "bump dependency", "update library", or security patch bumps.
---

# Safe Package Upgrade

Never bump version numbers blindly. Read the changelog and verify actual usage first.

## Protocol

1. Check the **current installed version** and the **target version** (prefer one major bump at a time).
2. Read the release notes / migration guide for **breaking changes** between those two versions.
3. Search the repo for every import/usage of the package and list which breaking changes actually apply.
4. Apply the upgrade + only the required migration edits (prefer official codemods if available).
5. Run install, typecheck, build, and tests — fix regressions immediately.
6. Confirm lockfile diff only touches the intended package tree (and note any peer-dependency conflicts).
