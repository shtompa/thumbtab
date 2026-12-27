# autopilot

**35 lean, plain-English AI agent skills** for spending fewer tokens, fighting context rot, and shipping cleaner code on rails.

Works with **Google Antigravity**, **Claude Code**, **OpenAI Codex CLI**, **Cursor**, and any agent that reads `SKILL.md`.

![Skills](https://img.shields.io/badge/skills-35-blue)
![Zero Dependencies](https://img.shields.io/badge/scripts-Python%20stdlib-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## Why `autopilot`?

Most AI coding sessions waste tokens and accuracy in the same 3 ways:
1. **Context bloat** — reading whole files, raw PDFs, uncompressed screenshots, and 500-line test logs.
2. **Guess-and-patch loops** — coding before clarifying, guessing outdated APIs, or skipping verification.
3. **Heavyweight overhead** — giant system prompts loaded on every single turn.

`autopilot` fixes all three with **35 small, plain-English `SKILL.md` playbooks** (~352 tokens avg/skill) that enforce hard gates (Iron Laws, Red Flags, compact anti-rationalization tables, and `✅/❌` examples) while loading only when needed via progressive disclosure — plus **7 zero-dependency Python helpers** that actually compress inputs before they reach the model.

## How a Task Runs on `autopilot`

```mermaid
flowchart LR
    A["Task"] --> B["using-best-skill\n(pick 1 best skill)"]
    B --> C["Compress Inputs\nrepo-mapper / file-to-md / image-to-md"]
    C --> D["Clarify & Plan\nask-before-coding / plan-token-budget"]
    D --> E["Execute Cleanly\ndiff-only-editor / tests-first"]
    E --> F["Verify & Ship\nverify-before-done / write-pr-and-commit"]
```

## Quick Install

### Option 1: Native Plugins (One-Step Bundle)

#### Claude Code
```bash
/plugin marketplace add shtompa/autopilot
/plugin install autopilot@autopilot-marketplace
```
*(Or test locally: `claude --plugin-dir ./autopilot`)*

#### Google Antigravity
```bash
git clone https://github.com/shtompa/autopilot.git ~/.gemini/config/plugins/autopilot
```
*(Then enable **Autopilot** in Customizations / Plugins — restart Antigravity if the new directory isn't cached yet.)*

#### Cursor
Includes `.cursor-plugin/plugin.json` at the repo root, or install skills directly via `npx skills add shtompa/autopilot -a cursor` or `./install.sh --tool cursor`.

#### More Native Plugin Manifests Included
This repo ships ready-to-load manifests for:
`.agents/plugins/`, `.antigravity-plugin/`, `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.devin-plugin/`, `.hermes-plugin/`, `.kimi-plugin/`, `.muse-plugin/`, `plugin.json`, and `gemini-extension.json` — all pointing to the same `skills/` directory with zero duplication, plus CI validation in `.github/workflows/validate.yml`.

### Option 2: `npx skills` (Any Agent)

```bash
# Install all 35 skills
npx skills add shtompa/autopilot

# Target a specific agent
npx skills add shtompa/autopilot -a antigravity
npx skills add shtompa/autopilot -a claude-code
npx skills add shtompa/autopilot -a codex
npx skills add shtompa/autopilot -a cursor

# Install globally
npx skills add shtompa/autopilot -a claude-code -g

# Install a single skill
npx skills add shtompa/autopilot --skill using-best-skill
```

### Option 3: Bundled Installer (Zero Dependencies)

```bash
git clone https://github.com/shtompa/autopilot.git
cd autopilot

# macOS / Linux
./install.sh --tool all --scope global
./install.sh --tool antigravity --scope project --target /path/to/your/project
./install.sh --tool claude --skills "using-best-skill,file-to-markdown,shorten-command-output"
./install.sh --tool all --scope global --dry-run
```

```powershell
# Windows (PowerShell)
.\install.ps1 -Tool all -Scope global
.\install.ps1 -Tool antigravity -Scope project -Target C:\path\to\your\project
.\install.ps1 -Tool claude -Skills "using-best-skill,file-to-markdown" -DryRun
```

## Auto-Activation & Bundled Sub-Agents

- **Always-on router:** `rules/using-best-skill.md` (Antigravity native rule) + `hooks/session-start` / `hooks/hooks.json` (`SessionStart` hook for Claude Code / Cursor / Codex) + `GEMINI.md` (Gemini CLI). Includes a `<SUBAGENT-STOP>` guard so scoped sub-agents skip re-routing, and is byte-synced with `skills/using-best-skill/SKILL.md` in CI.
- **3 read-only sub-agents (`agents/`):**
  - [`repo-scout`](agents/repo-scout.md) — locates exact files, symbols, and callers in ≤ 10 lines with `file:line`.
  - [`diff-reviewer`](agents/diff-reviewer.md) — reviews `git diff` for bugs, security risks, and scope creep by severity.
  - [`log-triager`](agents/log-triager.md) — clusters huge logs via `triage_logs.py` and returns the top root cause in ≤ 12 lines.

## Recommended Starter Stacks

Don't know where to start? Install one small combo first:

- **Maximum Token Savings:** `using-best-skill`, `file-to-markdown`, `image-to-markdown`, `shorten-command-output`, `repo-mapper`, `read-only-needed-lines`, `short-answers`
- **Bug-Fixing Stack:** `root-cause-debugger`, `error-log-triager`, `check-what-breaks`, `verify-before-done`
- **Clean Feature Shipping:** `ask-before-coding`, `tests-first`, `diff-only-editor`, `security-diff-review`, `write-pr-and-commit`

## Skill Catalog, Token Savings & Performance Impact (35)

> **Note:** Exact token savings depend on repo size, file type, and task. Figures marked **measured** come from local smoke tests on this repo; ranges are typical estimates for everyday coding sessions. All 35 `SKILL.md` files combined weigh only ~12.3k tokens (~352 avg/skill) and load on demand via progressive disclosure.

### Meta & Discovery (1)
| Skill | Feature | Est. Token Savings | Performance Improvement |
| :--- | :--- | :--- | :--- |
| [`using-best-skill`](skills/using-best-skill/SKILL.md) | Scans local skills (global, plugins, built-ins) first, then searches online registries to pick the best skill for any task. | **30–70%** (avoids loading multiple wrong/overlapping skills) | Picks the exact playbook on turn 1 instead of improvising. |

### Token-Saving & Context (9)
| Skill | Feature | Est. Token Savings | Performance Improvement |
| :--- | :--- | :--- | :--- |
| [`file-to-markdown`](skills/file-to-markdown/SKILL.md) | Converts PDF, Word, Excel, PowerPoint, HTML, CSV, and JSON into clean cached `.md` (`scripts/to_markdown.py`). | **50–98%** (*measured: 98% on a 10.4 KB JSON → 171-char schema summary*) | Cleaner headings & tables reduce parsing mistakes and re-reads. |
| [`image-to-markdown`](skills/image-to-markdown/SKILL.md) | Resizes oversized images (no upscaling), runs local OCR first if available, and extracts screenshots/diagrams into cached `.md` (`scripts/prep_image.py`). | **60–95%** (zero vision tokens when OCR suffices; never re-sends images on later turns) | Structured text/tables/Mermaid are more accurate to code from than raw pixels. |
| [`plan-token-budget`](skills/plan-token-budget/SKILL.md) | Sets a strict file/read/step budget before starting a large task. | **25–50%** (prevents runaway exploration) | Forces focused, phase-by-phase execution with fewer detours. |
| [`short-answers`](skills/short-answers/SKILL.md) | Cuts filler and pleasantries; outputs diffs, commands, and crisp bullets. | **40–75%** output tokens | Faster responses and easier-to-scan technical answers. |
| [`repo-mapper`](skills/repo-mapper/SKILL.md) | Prints a compact file-to-symbol map before reading full source files (`scripts/repo_map.py`). | **50–85%** vs. reading whole files to locate code | Finds the right 1–3 files immediately with fewer turns. |
| [`shorten-command-output`](skills/shorten-command-output/SKILL.md) | Wraps noisy CLI commands to collapse passing logs and surface only errors/counts (`scripts/compact_run.py`). | **60–90%** (*measured: 69% on a 26-line failing output → 8 lines*) | Keeps stack traces sharp instead of burying them in log noise. |
| [`read-only-needed-lines`](skills/read-only-needed-lines/SKILL.md) | Enforces grep/symbol-first search, bounded line reads, and skipping lockfiles/bundles. | **50–80%** input tokens on large repos | Reduces attention dilution ("lost-in-the-middle" bugs). |
| [`session-handoff`](skills/session-handoff/SKILL.md) | Writes a dense `HANDOFF.md` (≤ 40 lines) to continue in a fresh chat or cheaper model. | **80–95%** vs. carrying a long stale chat history | Restores sharp reasoning quality after long sessions. |
| [`skill-auditor`](skills/skill-auditor/SKILL.md) | Audits `SKILL.md` files for token bloat, frontmatter issues, and trigger quality (`scripts/audit_skills.py`). | **20–60%** on bloated instruction packs | Improves skill trigger accuracy and cuts baseline prompt overhead. |

### Performance & Reliability (9)
| Skill | Feature | Est. Token Savings | Performance Improvement |
| :--- | :--- | :--- | :--- |
| [`ask-before-coding`](skills/ask-before-coding/SKILL.md) | Asks 3–5 sharp clarifying questions on vague tasks before writing any code. | **30–60%** (avoids full rewrites from wrong assumptions) | Higher first-try accuracy and alignment with what you actually wanted. |
| [`check-what-breaks`](skills/check-what-breaks/SKILL.md) | Maps every caller, test, and consumer affected before editing shared code or configs. | **15–40%** (fewer fix-up loops from broken callers) | Prevents surprise regressions across modules and clients. |
| [`parallel-git-folder`](skills/parallel-git-folder/SKILL.md) | Uses isolated `git worktree` folders for risky or parallel agent tasks. | Indirect (avoids conflict-resolution retries) | Safe parallel execution without agents overwriting each other. |
| [`verify-before-done`](skills/verify-before-done/SKILL.md) | Blocks "done/fixed" claims until exact test/build/typecheck output exits `0`. | **10–30%** (catches failures before moving on) | Eliminates silent breakage and premature "looks good" replies. |
| [`model-router`](skills/model-router/SKILL.md) | Routes mechanical work to smaller/cheaper models and keeps hard reasoning on the main model. | **30–70%** cost savings on mixed workloads | Faster parallel execution while preserving top-tier quality where it counts. |
| [`scratchpad-memory`](skills/scratchpad-memory/SKILL.md) | Persists multi-step state in a compact `NOTES.md` (≤ 50 lines) outside chat history. | **20–40%** (stops re-exploring after long loops) | Prevents attention drift and forgotten constraints on big tasks. |
| [`check-installed-docs`](skills/check-installed-docs/SKILL.md) | Checks exact installed versions in manifests/types before coding against external APIs. | **20–50%** (eliminates deprecated-API fix loops) | Dramatically fewer version-mismatch and hallucinated-import bugs. |
| [`subagent-delegator`](skills/subagent-delegator/SKILL.md) | Isolates read-heavy exploration in sub-agents returning ≤ 10-line summaries. | **40–80%** main-thread context saved | Keeps the main reasoning thread clean and accurate. |
| [`diff-only-editor`](skills/diff-only-editor/SKILL.md) | Enforces minimal, scoped edits with zero drive-by refactors or formatting churn. | **20–50%** output tokens on edits | Fewer unintended side effects and much faster code reviews. |

### Single-Task Specialists (16)
| Skill | Feature | Est. Token Savings | Performance Improvement |
| :--- | :--- | :--- | :--- |
| [`root-cause-debugger`](skills/root-cause-debugger/SKILL.md) | Reproduce → Isolate → Hypothesize → Test → Minimal fix → Verify (stops after 2 failed tries). | **25–60%** (cuts guess-and-patch retry loops) | Fixes real root causes instead of masking symptoms. |
| [`tests-first`](skills/tests-first/SKILL.md) | Red → Green → Refactor loop with edge-case assertions. | **10–30%** (fewer regression-debugging rounds) | Produces tests that actually catch bugs instead of smoke checks. |
| [`security-diff-review`](skills/security-diff-review/SKILL.md) | Audits `git diff` against a tight OWASP/auth/secrets checklist with severity ratings. | **40–70%** vs. scanning the entire repo | Catches high-severity flaws before merge with exact patches. |
| [`safe-refactor`](skills/safe-refactor/SKILL.md) | Maps callers first, refactors in thin slices, verifies after each slice. | **15–40%** (prevents broken-import cascades) | Zero behavior regressions during multi-file cleanups. |
| [`db-migration-guard`](skills/db-migration-guard/SKILL.md) | Reviews SQL/ORM migrations for destructive ops, locks, missing indexes, and rollbacks. | Indirect (prevents costly incident fixes) | Safer zero-downtime schema rollouts in production. |
| [`flaky-test-hunter`](skills/flaky-test-hunter/SKILL.md) | Stress-tests intermittent failures and checks clock, async, state, order, and network causes. | **20–50%** (stops chasing false failures) | Deterministic fixes instead of flaky `sleep()` workarounds. |
| [`error-log-triager`](skills/error-log-triager/SKILL.md) | Deduplicates huge logs/stack traces into ranked error clusters (`scripts/triage_logs.py`). | **70–95%** on repetitive crash/CI logs | Pinpoints the #1 root error instead of downstream cascades. |
| [`write-pr-and-commit`](skills/write-pr-and-commit/SKILL.md) | Drafts crisp Conventional Commit messages and PR descriptions straight from `git diff`. | **30–60%** vs. reading whole files to summarize | Accurate, scannable PRs with zero invented claims. |
| [`api-contract-checker`](skills/api-contract-checker/SKILL.md) | Compares backend routes/schemas against frontend callers side-by-side. | **20–40%** (cuts 400/422 back-and-forth) | Catches casing, path, nullability, and status mismatches early. |
| [`find-slow-code`](skills/find-slow-code/SKILL.md) | Measure-first profiling (N+1 queries, bundles, re-renders) with before/after numbers. | **15–35%** (avoids blind optimization churn) | Proven, measurable speedups with minimal code complexity. |
| [`safe-package-upgrade`](skills/safe-package-upgrade/SKILL.md) | Checks changelogs, breaking APIs, and peer deps before bumping packages. | **20–50%** (avoids broken-build debugging) | Clean dependency upgrades with minimal lockfile churn. |
| [`fix-ci-errors`](skills/fix-ci-errors/SKILL.md) | Reproduces the exact failing CI/GitHub Actions step locally and fixes only the pipeline failure. | **25–55%** (stops blind "fix CI" commits) | Fast green pipelines matching CI runtime and flags. |
| [`accessibility-check`](skills/accessibility-check/SKILL.md) | Audits semantic HTML, keyboard support, ARIA labels, focus, and contrast on UI code. | **10–25%** (fewer post-review UI rewrites) | Production-ready, keyboard- and screen-reader-friendly UI. |
| [`design-api-first`](skills/design-api-first/SKILL.md) | Drafts routes, request/response schemas, errors, and versioning before implementing. | **25–50%** (avoids rewriting bad endpoints) | Cleaner, backward-compatible API contracts from day 1. |
| [`plain-english-docs`](skills/plain-english-docs/SKILL.md) | Strips stiff AI-sounding prose from READMEs/docs and verifies code snippets match the repo. | **20–40%** shorter, clearer docs | Faster onboarding and zero broken copy-paste commands. |
| [`test-ai-prompts`](skills/test-ai-prompts/SKILL.md) | Builds small deterministic + rubric evals for LLM prompts and reports score deltas. | Indirect (prevents regression debugging) | Catches silent prompt/model quality drops before shipping. |

## Security & Validation

All 7 bundled helper scripts are **pure Python 3 stdlib** — no hidden network calls, no third-party dependencies, and no credential access. Optional converters (`pymupdf4llm`, `markitdown`, `docling`, `tesseract`, Pillow) are only used if you already installed them yourself.

Run the validator anytime:

```bash
python3 scripts/validate-skills.py --strict
python3 -m unittest discover -s tests -v
python3 skills/skill-auditor/scripts/audit_skills.py skills
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). New skills must stay lean, use plain-English kebab-case names, include clear trigger phrases, Iron Law, Red Flags, and a `✅/❌` example, and pass both checks above.

## License

MIT
