---
name: check-installed-docs
description: Use before writing code against fast-changing frameworks, SDKs, or third-party APIs to avoid deprecated-syntax hallucinations. Triggers on version-sensitive APIs, "check the docs", or build/import errors from external packages.
---

# Check Installed Docs

> **Iron Law:** `CHECK THE EXACT INSTALLED VERSION BEFORE USING ANY VERSION-SENSITIVE API.`

## Protocol

1. Read the manifest or lockfile first (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`) for the **exact version**.
2. Inspect local types/source (`node_modules/<pkg>/*.d.ts` or installed package code) when available — exact and zero-network.
3. If docs are still needed, fetch official docs or release notes for that **specific version**.
4. Verify method names, flags, return types, and breaking changes before editing.
5. Cite the verified version in your final note if it shaped the fix.

## Red Flags — STOP
- Coding Next.js / Tailwind / AI SDK / Pydantic calls purely from memory.
- Switching flags repeatedly after build errors without checking the installed version.

## Example
- ✅ Check `package.json` (`zod: ^4.1.0`) → inspect `.d.ts` → use exact v4 API on try #1.
- ❌ Guess v3 Zod syntax, hit type error, patch twice before noticing v4 is installed.
