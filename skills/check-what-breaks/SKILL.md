---
name: check-what-breaks
description: Use before changing a shared function, type, API, database column, or config key to map every caller and downstream consumer that could break. Triggers on "what will break", "blast radius", "check impact", or editing shared code.
---

# Check What Breaks

Know every caller *before* you change a shared contract.

## Protocol

1. Search the codebase for the exact symbol, route, env var, or column name (including tests, configs, docs, and dynamic string references).
2. Group hits into 4 buckets:
   - **Direct callers** (same package/app)
   - **External/cross-boundary callers** (frontend, mobile, cron jobs, webhooks, CLI scripts)
   - **Tests & mocks**
   - **Config / migrations / docs**
3. Assign risk level:
   - **LOW:** Internal only, typed, covered by tests.
   - **MEDIUM:** Multiple modules or untyped callers.
   - **HIGH:** Public API, persisted data, auth, billing, or external clients.
4. For `MEDIUM`/`HIGH`, list the exact compatibility step (optional field, deprecation window, or migration) before editing.
