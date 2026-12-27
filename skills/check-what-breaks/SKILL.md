---
name: check-what-breaks
description: Use before changing a shared function, type, API, database column, or config key to map every caller and downstream consumer that could break. Triggers on "what will break", "blast radius", "check impact", or editing shared code.
---

# Check What Breaks

> **Iron Law:** `NO SHARED-CONTRACT EDITS BEFORE MAPPING EVERY CALLER.`

## Protocol

1. Search the repo for the exact symbol, route, env var, or column name (including tests, configs, docs, and dynamic strings).
2. Group hits into 4 buckets:
   - **Direct callers** (same package/module)
   - **Cross-boundary callers** (frontend, mobile, cron, webhooks, CLI)
   - **Tests & mocks**
   - **Config / migrations / docs**
3. Rate risk:
   - **LOW:** Internal, typed, test-covered.
   - **MEDIUM:** Multiple modules or untyped callers.
   - **HIGH:** Public API, persisted data, auth, billing, or external clients.
4. For `MEDIUM`/`HIGH`, state the compatibility step (optional field, fallback, or phased migration) before editing.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "TypeScript will catch it all" | Types miss dynamic strings, JSON payloads, DB rows, and external clients. |
| "Only one file imports this" | Search first — assumptions miss tests, scripts, and re-exports. |

## Red Flags — STOP
- Renaming/removing a field or export before running repo-wide search.
- Changing a shared default value without listing consumers.

## Example
- ✅ `grep` finds 3 backend handlers, 1 frontend hook, and 2 fixtures → update contract safely with fallback.
- ❌ Rename `userId` → `accountId` in one service and silently break the frontend and webhooks.
