---
name: plain-english-docs
description: Use when writing or editing READMEs, guides, changelogs, docstrings, or technical explanations so they read like a clear human engineer instead of verbose AI boilerplate. Triggers on "rewrite docs", "humanize", "clean up README", or "plain English docs".
---

# Plain-English Docs

> **Iron Law:** `CUT BUZZWORDS AND VERIFY EVERY COMMAND AGAINST THE REAL REPO.`

## Protocol

1. Delete AI filler: `"seamless"`, `"leverage"`, `"robust"`, `"cutting-edge"`, `"empower"`, `"effortlessly"`, `"comprehensive solution"`.
2. Lead with the action — show what it does and the exact quickstart command in the first 10 lines.
3. Use short sentences and active voice (`"Run npm test"`, not `"Users are encouraged to execute the test suite"`).
4. Cross-check every flag, file path, env var, and snippet against the actual codebase.
5. Say each fact once: prerequisites → install → example → troubleshooting.

## Red Flags — STOP
- Documenting a CLI flag or script path without verifying it exists.
- Writing three sentences of hype before telling the reader how to install.

## Example
- ✅ `Run python3 -m pytest to execute the test suite.`
- ❌ `Effortlessly leverage our robust, comprehensive validation suite to empower quality.`
