---
name: fix-ci-errors
description: Use when GitHub Actions, GitLab CI, or other CI/CD pipeline checks fail even though code appears to work locally. Triggers on "CI failed", "fix pipeline", "GitHub Actions error", or red PR checks.
---

# Fix CI Errors

> **Iron Law:** `REPRODUCE THE EXACT FAILING CI COMMAND LOCALLY — NO BLIND "FIX CI" COMMITS.`

## Protocol

1. Read the **first** failing step's log (ignore downstream cancelled/skipped jobs).
2. Open the workflow file (e.g., `.github/workflows/*.yml`) and copy exact runtime version, env vars, working dir, and flags.
3. Run that exact command locally (wrap with `shorten-command-output` if verbose).
4. Check the top 4 CI-only differences:
   - Runtime/OS/case-sensitive path mismatch (`Import` vs `import`)
   - Missing env vars, secrets, or stale cache
   - Lockfile drift (`npm ci` vs `npm install`)
   - Stricter flags (`--max-warnings=0`, `--frozen-lockfile`, `CI=true`)
5. Fix the root cause with a minimal diff, re-run locally, and confirm `exit 0`.

## Red Flags — STOP
- Pushing 3+ trial commits hoping CI turns green.
- Weakening CI flags (removing `--strict` or `|| true`) to hide a real failure.

## Example
- ✅ Run `CI=true npm run build` locally → reproduces case-sensitive import error → fix → green.
- ❌ Add `continue-on-error: true` to make the badge turn green.
