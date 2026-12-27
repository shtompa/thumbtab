---
name: security-diff-review
description: Use when reviewing a git diff, PR, or recent code changes for security vulnerabilities before merging or shipping. Triggers on "security review", "check for vulnerabilities", "audit this diff", or OWASP checks.
---

# Security Diff Review

Audit the **changed code** (`git diff`) and its direct callers against a tight, high-signal checklist.

## Checklist

1. **Auth & Access Control:** Missing auth checks, broken ownership checks (IDOR), privilege escalation.
2. **Injection:** Unparameterized SQL, shell command interpolation, template/HTML injection (XSS), path traversal.
3. **Secrets & Data Exposure:** Hardcoded tokens/keys, sensitive fields leaked in logs/errors/API responses.
4. **SSRF & Unsafe Requests:** Unvalidated user-supplied URLs fetched server-side.
5. **Input & State Safety:** Missing validation, unsafe deserialization, weak randomness for tokens, race conditions in balance/quota updates.
6. **Dependencies:** Newly added packages that are typosquatted, unmaintained, or unnecessary.

## Output Format

List findings sorted by severity (`CRITICAL` / `HIGH` / `MEDIUM` / `LOW`):
- `[SEVERITY] file:line — Vulnerability — Exact fix or patch`
If nothing is found, explicitly note what was checked and any areas not covered (e.g., runtime infra).
