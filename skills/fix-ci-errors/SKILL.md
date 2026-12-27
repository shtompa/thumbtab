---
name: fix-ci-errors
description: Use when GitHub Actions, GitLab CI, or other CI/CD pipeline checks fail even though code appears to work locally. Triggers on "CI failed", "fix pipeline", "GitHub Actions error", or red PR checks.
---

# Fix CI Errors

Reproduce the exact CI step locally instead of pushing blind "fix CI" commits.

## Protocol

1. Read the **first** failing step's log (ignore downstream cancelled/skipped jobs).
2. Open the workflow file (e.g., `.github/workflows/*.yml`) and note exact runtime version, env vars, working directory, and command flags.
3. Run that exact command locally (use `shorten-command-output` if verbose).
4. Check the top 4 CI-only differences:
   - Runtime/OS/case-sensitive filesystem mismatch
   - Missing env vars, secrets, or stale cache
   - Lockfile drift (`npm ci` vs `npm install`)
   - Stricter flags (`--max-warnings=0`, `--frozen-lockfile`, `CI=true`)
5. Fix the root cause with a minimal diff, re-run the exact command locally, and confirm `exit 0`.
