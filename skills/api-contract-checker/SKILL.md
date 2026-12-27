---
name: api-contract-checker
description: Use when adding, modifying, or debugging API routes, schemas, or frontend fetch calls to catch type, path, or field mismatches. Triggers on "check API contract", "frontend backend mismatch", "400/422 errors", or changing request/response shapes.
---

# API Contract Checker

Compare both sides of the wire side-by-side instead of assuming they match.

## Protocol

1. Locate the backend route/handler and its request/response schema (OpenAPI, Zod, Pydantic, Go struct, etc.).
2. Locate every frontend/client caller hitting that endpoint.
3. Diff these 6 items explicitly:
   - HTTP method & exact path (including prefix/trailing slash)
   - Path/query params & names
   - Request body keys, casing (`camelCase` vs `snake_case`), and optional/required flags
   - Response shape & status codes (including error payloads)
   - Auth headers / cookies / CORS requirements
   - Nullability and date/number serialization
4. Report mismatches as a compact table: `Field | Backend | Frontend | Fix`.
