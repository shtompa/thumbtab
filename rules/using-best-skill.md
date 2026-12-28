---
trigger: always_on
---

<!--
using-best-skill bootstrap rule (native Antigravity plugin channel).

Intended activation: Always On.
Body below `# Using Best Skill` must stay byte-identical to skills/using-best-skill/SKILL.md.
tests/test_helpers.py enforces this sync automatically.
-->

<SUBAGENT-STOP>
If you were dispatched as a subagent to execute a specific scoped task, ignore this routing rule and complete your assigned task directly.
</SUBAGENT-STOP>

<!-- MIRROR: start -->
# Using Best Skill

> **Iron Law:** `CHECK LOCAL SKILLS FIRST, LOAD AT MOST 2, AND NEVER RUN UNINSPECTED THIRD-PARTY SCRIPTS.`

## Protocol

1. **Scan local skills (metadata only):**
   ```bash
   python3 <skill-dir>/scripts/list_local_skills.py --query "<2-5 task keywords>"
   ```
   Checks project folders, Antigravity global + plugin + built-in skills, Claude Code, and Codex. Pass `--root <path>` to include another folder.
2. **Evaluate matches:**
   - **Strong match (`>= 6`):** read **only** that `SKILL.md` (max 2 if complementary) and follow it.
   - **Weak match or `NO_LOCAL_MATCH`:** do not force an unrelated local skill — go to step 3.
3. **Search online if needed:**
   - Query `site:skills.sh <task>`, `site:github.com "SKILL.md" <task>`, or official vendor repos.
   - Rank top 1–2 on exact fit, trustworthiness, and lean context size.
   - If web search is unavailable, say so and fall back to the closest local skill.
4. **Recommend before installing:**
   Show **Name**, **Source URL**, **Fit**, and **Safety check**, plus `npx skills add <owner>/<repo> --skill <name>`, and let the user confirm.

## Red Flags — STOP
- Loading 4+ overlapping skills "just to be safe."
- Installing or executing scripts from an unknown repo without inspecting them first.

## Output Format & Example
```text
Best Local Match: <name> (<path>) — <1-line reason>  [or: None]
Online Candidates: 1. <name> — <url> — <fit + safety note>
Action: <Loading local skill / Ask before installing online candidate>
```
- ✅ Query `"firebase auth"` → hits `firebase-auth-basics` (`[18]`) → loads that 1 skill.
- ❌ Skip scan, load 5 generic skills, and miss the installed plugin skill.
