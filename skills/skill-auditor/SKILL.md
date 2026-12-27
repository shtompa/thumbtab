---
name: skill-auditor
description: Use when reviewing, optimizing, or trimming SKILL.md or AGENTS.md files to reduce always-on token overhead and sharpen trigger accuracy. Triggers on "audit skills", "optimize SKILL.md", "skills using too many tokens", or "trim instructions".
---

# Skill Auditor

> **Iron Law:** `MEASURE TOKEN COST FIRST — CUT PROSE, KEEP GATES.`

## Protocol

1. Run the auditor inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/audit_skills.py [skills_dir]
   ```
2. Flag: missing/bad YAML frontmatter, vague `description` (missing **when** to trigger), heavy files (`> 120 lines` / `> 800 tokens`), and rules duplicated across skills.
3. Recommend concrete cuts: move long tables into `references/`, move deterministic logic into `scripts/`, drop fluffy prose — **keep** Iron Laws and Red Flags.
4. Report total tokens before/after, top 3 heaviest files, and exact edits.

## Red Flags — STOP
- Guessing which skills are "bloated" without running the token count.
- Deleting safety gates just to shave 20 tokens.

## Example
- ✅ `Total: 14,200 -> 9,800 tokens; moved 180-line checklist to references/api.md.`
- ❌ Rewrite a skill loosely without measuring before/after tokens.
