---
name: using-best-skill
description: Use at the start of any non-trivial task to find the single best skill—checking locally installed skills across Antigravity, Claude Code, Codex, and Cursor first, then searching online registries if no strong local match exists. Triggers on "find the best skill", "which skill should I use", "using best skill", or unfamiliar workflows.
---

# Using Best Skill

Never wing a complex task or load five overlapping skills when one exact playbook fits.

## Protocol

1. **Scan local skills first (cheap metadata only):**
   Run the script located inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/list_local_skills.py --query "<2-5 task keywords>"
   ```
   (Automatically checks Antigravity global + plugin + built-in skills, Claude Code, Codex, and project skill folders. Pass `--root <path>` to include another directory.)
2. **Evaluate local matches:**
   - **Strong match** (covers the exact task/tool, typically score `>= 6`): read **only** that `SKILL.md` and follow it immediately.
   - If 2 skills complement each other (e.g., `repo-mapper` + `root-cause-debugger`), load at most 2.
   - **Weak match or `NO_LOCAL_MATCH`:** do not force an unrelated local skill — proceed to step 3.
3. **If no strong local match exists, search online:**
   - If web search is available, query reputable sources for `SKILL.md` or Agent Skills:
     - `site:skills.sh <task>`
     - `site:github.com "SKILL.md" <task>`
     - Official vendor repos (e.g., Anthropic, Vercel, Firebase, Trail of Bits).
   - Compare top 1–2 candidates on:
     1. Exact task fit (narrow > generic)
     2. Recency and repo trustworthiness
     3. Lean context footprint (short `SKILL.md`, clear triggers)
   - If web search is unavailable in this environment, tell the user and fall back to the closest local skill (or ask before improvising).
4. **Recommend before installing:**
   - Show the top 1–2 candidates with: **Name**, **Source URL**, **Why it fits**, and **Safety check**.
   - **Never** blindly execute scripts from an unknown third-party skill without inspecting them first.
   - Offer the install command (`npx skills add <owner>/<repo> --skill <name>`) and let the user confirm.

## Output Format

```text
Best Local Match: <skill-name> (<path>) — <1-line reason>  [or: None]
Online Candidates:
1. <name> — <url> — <1-line fit + safety note>
Action: <Loading local skill now / Ask user before installing online candidate>
```
