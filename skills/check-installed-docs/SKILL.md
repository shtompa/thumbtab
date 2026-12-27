---
name: check-installed-docs
description: Use before writing code against fast-changing frameworks, SDKs, or third-party APIs to avoid deprecated-syntax hallucinations. Triggers on version-sensitive APIs, "check the docs", or build/import errors from external packages.
---

# Check Installed Docs

Never guess API signatures from stale training memory when the repo tells you the exact installed version.

## Protocol

1. Check the manifest or lockfile first (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`) to read the **exact installed version**.
2. Inspect local type definitions (`node_modules/<pkg>/*.d.ts` or installed package source) when available — it's exact and zero-network.
3. If docs are needed for a newer/unfamiliar API, fetch official docs or release notes for that **specific version**.
4. Confirm method names, flags, return types, and breaking changes before editing code.
5. Cite the exact version verified in your final note if it affected the implementation.
