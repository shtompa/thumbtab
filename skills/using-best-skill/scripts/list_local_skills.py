#!/usr/bin/env python3
"""Scan locally installed SKILL.md files across agents and plugins, ranked by relevance."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

TOKEN_RE = re.compile(r"[a-z0-9]+")


def default_skill_roots() -> list[Path]:
    home = Path.home()
    roots = [
        Path.cwd() / ".agents" / "skills",
        Path.cwd() / ".agent" / "skills",
        Path.cwd() / ".claude" / "skills",
        home / ".gemini" / "config" / "skills",
        home / ".claude" / "skills",
        home / ".agents" / "skills",
        home / ".gemini" / "antigravity" / "builtin" / "skills",
    ]
    plugins_dir = home / ".gemini" / "config" / "plugins"
    if plugins_dir.is_dir():
        for p_skills in sorted(plugins_dir.glob("*/skills")):
            if p_skills.is_dir():
                roots.append(p_skills)
    return roots


def parse_meta(skill_md: Path) -> tuple[str, str]:
    try:
        text = skill_md.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return skill_md.parent.name, ""
    if not text.startswith("---\n"):
        return skill_md.parent.name, ""
    end = text.find("\n---\n", 4)
    if end == -1:
        return skill_md.parent.name, ""

    name = skill_md.parent.name
    desc_lines: list[str] = []
    in_desc = False
    for raw_line in text[4:end].splitlines():
        if in_desc:
            if raw_line.startswith((" ", "\t")):
                desc_lines.append(raw_line.strip())
                continue
            in_desc = False
        if ":" not in raw_line:
            continue
        k, v = raw_line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if k == "name" and v:
            name = v.strip('"').strip("'")
        elif k == "description":
            if v in {"|", ">", "|-", ">-", "|+", ">+"}:
                in_desc = True
                desc_lines = []
            else:
                desc_lines = [v.strip('"').strip("'")]
    return name, " ".join(desc_lines).strip()


def score(query_tokens: list[str], name: str, desc: str) -> int:
    if not query_tokens:
        return 0
    n_tokens = set(TOKEN_RE.findall(name.lower()))
    d_tokens = set(TOKEN_RE.findall(desc.lower()))
    total = 0
    matched_tokens = 0
    for tok in query_tokens:
        hit = False
        if tok in n_tokens:
            total += 5
            hit = True
        elif len(tok) >= 4 and any(t.startswith(tok) for t in n_tokens):
            total += 3
            hit = True

        if tok in d_tokens:
            total += 2
            hit = True
        elif len(tok) >= 4 and any(t.startswith(tok) for t in d_tokens):
            total += 1
            hit = True

        if hit:
            matched_tokens += 1

    # Bonus for covering multiple query words
    if matched_tokens > 1:
        total += matched_tokens * 2
    return total


def main() -> int:
    parser = argparse.ArgumentParser(description="List/rank local SKILL.md files.")
    parser.add_argument("--query", default="", help="Keywords to rank matching skills.")
    parser.add_argument("--root", action="append", default=[], help="Extra skills root directory.")
    parser.add_argument("--limit", type=int, default=12, help="Max results to print.")
    parser.add_argument("--min-score", type=int, default=2, help="Minimum score when querying.")
    args = parser.parse_args()

    roots = [Path(r).expanduser() for r in args.root] + default_skill_roots()
    seen_files: set[Path] = set()
    seen_names: set[str] = set()
    entries: list[tuple[int, str, str, Path]] = []
    q_tokens = [t for t in TOKEN_RE.findall(args.query.lower()) if len(t) >= 2]

    for root in roots:
        if not root.is_dir():
            continue
        for skill_md in sorted(root.glob("*/SKILL.md")):
            resolved = skill_md.resolve()
            if resolved in seen_files:
                continue
            seen_files.add(resolved)
            name, desc = parse_meta(skill_md)
            if name in seen_names:
                continue
            seen_names.add(name)
            sc = score(q_tokens, name, desc)
            entries.append((sc, name, desc, skill_md))

    if q_tokens:
        entries = [e for e in entries if e[0] >= args.min_score]
        entries.sort(key=lambda e: (-e[0], e[1]))
    else:
        entries.sort(key=lambda e: e[1])

    if not entries:
        print("NO_LOCAL_MATCH")
        return 0

    for sc, name, desc, path in entries[: args.limit]:
        short_desc = (desc[:110] + "...") if len(desc) > 113 else desc
        prefix = f"[{sc}] " if q_tokens else ""
        print(f"{prefix}{name}: {short_desc} ({path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
