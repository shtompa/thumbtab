---
name: security-diff-review
description: Use when reviewing a git diff, PR, or recent code changes for security vulnerabilities before merging or shipping. Triggers on "security review", "check for vulnerabilities", "audit this diff", or OWASP checks.
---

# Security Diff Review

> **Iron Law:** `AUDIT THE DIFF AND ITS CALLERS — NEVER ASSUME INTERNAL CODE IS SAFE.`

## Protocol (6-Point Checklist)

Inspect `git diff` (plus direct callers of modified auth/input paths) for:
1. **Auth & Access Control:** Missing auth, broken ownership checks (IDOR), privilege escalation.
2. **Injection:** Unparameterized SQL, shell interpolation, XSS/template injection, path traversal.
3. **Secrets & Data Leaks:** Hardcoded keys/tokens, PII or secrets printed to logs/errors/responses.
4. **SSRF & Unsafe Fetch:** Unvalidated user URLs fetched server-side.
5. **Input & State Safety:** Missing validation, unsafe deserialization, weak token randomness, race conditions on quotas/balances.
6. **Dependencies:** Newly added typosquatted, unmaintained, or unnecessary packages.

## Common Excuses
| Excuse | Reality |
| :--- | :--- |
| "It's an internal/admin endpoint" | Misrouted auth or compromised sessions expose internal routes too. |
| "It's just a quick script" | Scripts frequently handle prod tokens and untrusted filenames. |

## Red Flags — STOP
- Approving a diff without checking newly added SQL/shell/HTML/URL sinks.
- Reporting "looks secure" without listing what was checked and what wasn't.

## Output Format & Example
`[SEVERITY] file:line — Vulnerability — Exact patch` (`CRITICAL` / `HIGH` / `MEDIUM` / `LOW`).
- ✅ `[HIGH] api.py:42 — SQL string interpolation — Use parameterized cursor.execute(..., (uid,))`
- ❌ "Code looks mostly safe, maybe add more validation."
