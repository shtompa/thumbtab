---
name: skill-auditor
description: Use when reviewing, optimizing, or trimming SKILL.md or AGENTS.md files to reduce always-on token overhead and sharpen trigger accuracy. Triggers on "audit skills", "optimize SKILL.md", "skills using too many tokens", or "trim instructions".
---

# Skill Auditor

Measure and compress agent instruction files so progressive disclosure stays fast and cheap.

## Protocol

1. Run the bundled audit script inside **this skill's directory** (`<skill-dir>`) on the target skills folder:
   ```bash
   python3 <skill-dir>/scripts/audit_skills.py [skills_dir]
   ```
2. Flag any skill with:
   - Missing/malformed YAML frontmatter (`name`, `description`)
   - Vague `description` (doesn't say **when** to trigger)
   - High line/token count (target ≤ 120 lines / ≤ 800 tokens for `SKILL.md`)
   - Duplicate rules already covered by another skill or repo root instructions
3. Recommend concrete cuts: move long reference tables into `references/`, move deterministic parsing into `scripts/`, and cut prose explanations.

## Output Format

Report total estimated tokens before/after, the top 3 heaviest files, and exact compression edits.
