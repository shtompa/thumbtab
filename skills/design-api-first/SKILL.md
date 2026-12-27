---
name: design-api-first
description: Use when designing a new API endpoint, RPC contract, webhook, or backend interface before writing implementation code. Triggers on "design API", "new endpoint", "REST schema", or "define contract".
---

# Design API First

> **Iron Law:** `LOCK THE REQUEST, RESPONSE, AND ERROR CONTRACT BEFORE WRITING HANDLER CODE.`

## Protocol

Draft a compact spec and confirm before implementing:
1. **Route & Method:** Clear resource noun + HTTP method (or RPC name).
2. **Auth & Permissions:** Who can call it + ownership check.
3. **Request:** Path/query params, body fields, types, required/optional, validation limits.
4. **Success Response:** Exact status (`200`/`201`/`204`), stable JSON shape, pagination cursor if list.
5. **Errors:** Consistent `{ code, message, details? }` payload for `400`, `401`, `403`, `404`, `409`, `429`.
6. **Safety:** Idempotency key for retryable writes, rate limits, backward compatibility.

Match repo field casing (`camelCase` vs `snake_case`) consistently.

## Red Flags — STOP
- Writing database/handler code while inventing response keys on the fly.
- Returning raw stack traces or inconsistent error strings across endpoints.

## Example
- ✅ Define `POST /orders` (`201`, `{ id, status }`, `409` duplicate key) → get OK → implement.
- ❌ Build handler returning `{ ok: true, order_obj: ... }` while client expects `{ id }`.
