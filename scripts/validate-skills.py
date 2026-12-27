#!/usr/bin/env python3
"""Validate all skills in skills/*/SKILL.md for frontmatter, naming, and lean token budgets."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_LINES = 140
MIN_DESC_LEN = 25


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    raw = text[4:end]
    body = text[end + 5 :]
    meta: dict[str, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, body


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory not found", file=sys.stderr)
        return 1

    dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not dirs:
        print("ERROR: no skill directories found", file=sys.stderr)
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    total_chars = 0

    for d in dirs:
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        total_chars += len(text)

        parsed = parse_frontmatter(text)
        if parsed is None:
            errors.append(f"{d.name}: missing or malformed YAML frontmatter")
            continue
        meta, body = parsed
        name = meta.get("name", "")
        desc = meta.get("description", "")

        if name != d.name:
            errors.append(f"{d.name}: frontmatter name '{name}' != folder name '{d.name}'")
        if not NAME_RE.match(name):
            errors.append(f"{d.name}: name '{name}' must be lowercase kebab-case")
        if len(desc) < MIN_DESC_LEN:
            errors.append(f"{d.name}: description too short ({len(desc)} chars, min {MIN_DESC_LEN})")
        if not body.strip():
            errors.append(f"{d.name}: empty SKILL.md body")
        if len(lines) > MAX_LINES:
            warnings.append(f"{d.name}: {len(lines)} lines (recommended <= {MAX_LINES})")

        for script in sorted((d / "scripts").glob("*.py")) if (d / "scripts").is_dir() else []:
            try:
                compile(script.read_text(encoding="utf-8"), str(script), "exec")
            except SyntaxError as exc:
                errors.append(f"{d.name}: syntax error in {script.name}: {exc}")

    est_tokens = round(total_chars / 4)
    print(f"Checked {len(dirs)} skills (~{est_tokens} total tokens if all loaded at once).")
    for w in warnings:
        print(f"  WARN: {w}")
    for e in errors:
        print(f"  ERROR: {e}", file=sys.stderr)

    if errors:
        print(f"FAILED with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("OK: all skills valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
