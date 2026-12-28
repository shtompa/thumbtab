# Changelog

All notable changes to **thumbtab** are documented here.

## [1.0.1] - 2026-12-28

### Fixed
- **Antigravity rule activation:** added `trigger: always_on` YAML frontmatter to `rules/using-best-skill.md` so Antigravity actually loads the router rule (`rules 0` → `rules 1` in `agy plugin validate`).
- **Claude Code strict hook validation:** quoted `${CLAUDE_PLUGIN_ROOT}/hooks/session-start` in `hooks/hooks.json` so paths with spaces don't split and `claude plugin validate . --profile directory --strict` passes with zero warnings.
- **Hook context cleanup:** stripped leading YAML frontmatter in `hooks/session-start` before injecting `rules/using-best-skill.md` into `additionalContext`.
- **Manifest alignment:** synced `version`, `author`, and `repository` across `plugin.json` and `.antigravity-plugin/plugin.json` (removed unknown top-level `license` field from `.antigravity-plugin/plugin.json`), updated `.cursor-plugin/plugin.json` to use object `author` and `logo: "./assets/logo.svg"`, and bumped all manifests to `1.0.1`.

## [1.0.0] - 2026-12-28

### Added
- **35 lean, plain-English AI agent skills** (~352 avg tokens/skill) with boxed Iron Laws, `Red Flags — STOP`, inline `✅ / ❌` examples, and compact `Excuse | Reality` anti-rationalization tables on core skills.
- **7 zero-dependency Python 3 stdlib helper scripts** (`list_local_skills.py`, `to_markdown.py`, `prep_image.py`, `compact_run.py`, `triage_logs.py`, `repo_map.py`, `audit_skills.py`).
- **Always-on router bootstrap rule:** `rules/using-best-skill.md` with `<SUBAGENT-STOP>` guard (byte-synced with `skills/using-best-skill/SKILL.md`).
- **`SessionStart` hook:** `hooks/session-start` + `hooks/hooks.json` for Claude Code / Cursor / Codex runtimes, auto-resolving `<skill-dir>` and injecting the bootstrap rule via valid JSON.
- **Gemini CLI context link:** `GEMINI.md` + `contextFileName` in `gemini-extension.json`.
- **3 bundled read-only sub-agents (`agents/`):** `repo-scout.md`, `diff-reviewer.md`, `log-triager.md`.
- **Native plugin manifests across ecosystems:** `plugin.json`, `gemini-extension.json`, `.agents/plugins/`, `.antigravity-plugin/`, `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.devin-plugin/`, `.hermes-plugin/`, `.kimi-plugin/`, and `.muse-plugin/` — all aligned to `1.0.0`.
- **Cross-tool installers:** `install.sh` (macOS/Linux) and `install.ps1` (Windows PowerShell).
- **Automated validation, tests & CI:** `scripts/validate-skills.py --strict`, `tests/test_helpers.py` (`python3 -m unittest`), `tests/routing_cases.json` (16 isolated routing checks), and `.github/workflows/validate.yml`.
- **Community & repo templates:** `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, and `.github/PULL_REQUEST_TEMPLATE.md`.
