## Summary
- 

## Quality & Security Checklist
- [ ] Plain-English kebab-case skill name and clear trigger description (if adding/editing a skill)
- [ ] Includes `> **Iron Law:**`, `## Red Flags — STOP`, and `✅ / ❌` example (if adding/editing a skill)
- [ ] Any helper scripts are pure Python 3 stdlib with no hidden network calls and use `<skill-dir>/scripts/...`
- [ ] `rules/using-best-skill.md` kept in sync (if editing `using-best-skill`)
- [ ] No secrets, credentials, `.env*` files, or unintended scratch files included
- [ ] `python3 scripts/validate-skills.py --strict` passes
- [ ] `python3 -m unittest discover -s tests -v` passes
- [ ] Any workflow changes use least-privilege `permissions`, `persist-credentials: false`, and full commit SHA pins
