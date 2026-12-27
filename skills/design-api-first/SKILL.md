---
name: design-api-first
description: Use when designing a new API endpoint, RPC contract, webhook, or backend interface before writing implementation code. Triggers on "design API", "new endpoint", "REST schema", or "define contract".
---

# Design API First

Write the contract before the handler. Bad API shapes are expensive to undo once clients depend on them.

## Protocol

Draft a compact spec before coding:

1. **Route & Method:** Clear resource noun + HTTP method (or RPC name).
2. **Auth & Permissions:** Who can call it, what ownership check runs.
3. **Request:** Path/query params, body fields, types, required vs optional, validation limits.
4. **Success Response:** Exact status code (`200`/`201`/`204`), stable JSON shape, pagination cursor if list.
5. **Error Responses:** Consistent payload (`code`, `message`, `details?`) for `400`, `401`, `403`, `404`, `409`, `429`.
6. **Safety:** Idempotency key for retryable writes, rate limits, backward compatibility for existing clients.

Keep field casing consistent with the rest of the repo. Get approval on the shape before implementing.
