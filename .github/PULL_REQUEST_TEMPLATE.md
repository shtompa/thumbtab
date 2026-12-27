## Summary
- 

## Checklist
- [ ] Plain-English kebab-case skill name and clear trigger description
- [ ] Includes `> **Iron Law:**`, `## Red Flags — STOP`, and `✅ / ❌` example (if adding/editing a skill)
- [ ] Any helper scripts are pure Python 3 stdlib and use `<skill-dir>/scripts/...`
- [ ] `rules/using-best-skill.md` kept in sync (if editing `using-best-skill`)
- [ ] `python3 scripts/validate-skills.py --strict` passes
- [ ] `python3 -m unittest discover -s tests -v` passes
