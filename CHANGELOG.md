# Changelog

All notable changes to **autopilot** are documented here.

## [1.2.0] - 2026-12-28

### Added
- **Always-on bootstrap rule:** `rules/using-best-skill.md` with `<SUBAGENT-STOP>` guard (byte-synced with `skills/using-best-skill/SKILL.md`).
- **`SessionStart` hook:** `hooks/session-start` + `hooks/hooks.json` for Claude Code / Cursor / Codex runtimes, auto-resolving `<skill-dir>` and injecting the bootstrap rule via valid JSON.
- **Gemini CLI context link:** `GEMINI.md` + `contextFileName` in `gemini-extension.json`.
- **3 bundled read-only sub-agents (`agents/`):** `repo-scout.md`, `diff-reviewer.md`, `log-triager.md`.
- **Automated unit tests & routing benchmark:** `tests/test_helpers.py` (`python3 -m unittest`) and `tests/routing_cases.json` (16 isolated routing checks).
- **Windows installer:** `install.ps1` mirroring `install.sh`.
- **Community & release templates:** `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, and `.github/PULL_REQUEST_TEMPLATE.md`.

### Changed
- CI (`.github/workflows/validate.yml`) now runs `python3 -m unittest discover -s tests -v` in addition to `--strict` validation and manifest checks.
- Aligned all 11 versioned plugin manifests to `1.2.0`.

## [1.1.0] - 2026-12-28

### Changed
- Upgraded all 35 skills with boxed Iron Laws, `Red Flags — STOP`, inline `✅ / ❌` examples, and compact `Excuse | Reality` anti-rationalization tables on the 8 highest-stakes core skills (~352 avg tokens/skill).
- Upgraded `scripts/validate-skills.py` with `--strict` checks and `--help` smoke tests for all 7 Python helpers.

## [1.0.1] - 2026-12-28

### Added
- Native plugin manifests for `.agents/plugins/`, `.antigravity-plugin/`, `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.devin-plugin/`, `.hermes-plugin/`, `.kimi-plugin/`, `.muse-plugin/`, and `gemini-extension.json`.
- CI workflow `.github/workflows/validate.yml`.

## [1.0.0] - 2026-12-28

### Added
- Initial release with 35 plain-English AI agent skills, 7 zero-dependency Python helper scripts, `install.sh`, and `scripts/validate-skills.py`.
