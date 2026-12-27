---
name: api-contract-checker
description: Use when adding, modifying, or debugging API routes, schemas, or frontend fetch calls to catch type, path, or field mismatches. Triggers on "check API contract", "frontend backend mismatch", "400/422 errors", or changing request/response shapes.
---

# API Contract Checker

> **Iron Law:** `DIFF BOTH SIDES OF THE WIRE SIDE-BY-SIDE — NEVER ASSUME THEY MATCH.`

## Protocol

1. Open the backend route/handler and schema (OpenAPI, Zod, Pydantic, Go struct, etc.).
2. Open every frontend/client caller hitting that endpoint.
3. Compare these 6 items explicitly:
   - HTTP method & exact path (prefix, trailing slash)
   - Path/query parameter names
   - Body keys, casing (`camelCase` vs `snake_case`), required/optional flags
   - Response shape & status codes (including error payloads)
   - Auth headers / cookies / CORS
   - Nullability and date/number serialization
4. Report mismatches as: `Field | Backend | Frontend | Fix`.

## Red Flags — STOP
- Changing a response key without checking all client callers.
- Guessing field casing from memory instead of reading the schema.

## Example
- ✅ `user_id | required int | sends userId (str) | align to user_id int`.
- ❌ Assume the 422 is a CORS bug without comparing request vs schema keys.
