# Contributing to autopilot

Thanks for helping keep **autopilot** lean, plain-English, and reliable.

## Skill Standards

Every skill in `skills/<name>/SKILL.md` should:
1. Use a **plain-English kebab-case name** anyone can understand at a glance.
2. Include YAML frontmatter (`name`, `description`) with explicit trigger wording (`Use when... Triggers on...`).
3. Include a boxed **`> **Iron Law:**`**, crisp numbered **Protocol**, **`## Red Flags — STOP`**, and one inline **`✅ / ❌`** example.
4. Stay lean (target `≤ 650` tokens / `≤ 80` lines; hard cap `900` tokens).
5. Reference bundled scripts as `<skill-dir>/scripts/<file>.py` (pure Python 3 stdlib only — no hidden network calls or third-party deps).

## If You Edit `skills/using-best-skill/SKILL.md`

Keep `rules/using-best-skill.md` synced from `# Using Best Skill` onward — `tests/test_helpers.py` verifies exact byte equality.

## Required Checks Before Opening a PR

```bash
python3 scripts/validate-skills.py --strict
python3 -m unittest discover -s tests -v
```
