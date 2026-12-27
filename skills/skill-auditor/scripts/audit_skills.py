#!/usr/bin/env python3
"""Audit SKILL.md files for token footprint, line count, and frontmatter quality."""
from __future__ import annotations

import argparse
from pathlib import Path


def parse_desc(text: str) -> tuple[bool, str]:
    if not text.startswith("---\n"):
        return False, ""
    end = text.find("\n---\n", 4)
    if end == -1:
        return False, ""
    for line in text[4:end].splitlines():
        if line.strip().startswith("description:"):
            return True, line.split(":", 1)[1].strip().strip('"').strip("'")
    return True, ""


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit SKILL.md token footprint.")
    parser.add_argument("target", nargs="?", default="skills", help="Skills directory.")
    parser.add_argument("--max-tokens", type=int, default=800)
    args = parser.parse_args()

    root = Path(args.target).resolve()
    files = sorted(root.glob("*/SKILL.md"))
    if not files:
        print(f"No SKILL.md files found in {root}")
        return 0

    rows: list[tuple[int, int, str, list[str]]] = []
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        lines = len(text.splitlines())
        est_tokens = round(len(text) / 4)
        ok_fm, desc = parse_desc(text)
        flags: list[str] = []
        if not ok_fm:
            flags.append("BAD_FRONTMATTER")
        elif len(desc) < 25:
            flags.append("SHORT_DESC")
        elif "when" not in desc.lower() and "use " not in desc.lower():
            flags.append("WEAK_TRIGGER")
        if est_tokens > args.max_tokens:
            flags.append(f"HEAVY(>{args.max_tokens}t)")
        rows.append((est_tokens, lines, f.parent.name, flags))

    rows.sort(reverse=True)
    total = sum(r[0] for r in rows)
    print(f"Skills: {len(rows)} | Total est. tokens: ~{total}")
    print(f"{'SKILL':<26} {'LINES':>5} {'TOKENS':>7}  FLAGS")
    for tokens, lines, name, flags in rows:
        flag_str = ", ".join(flags) if flags else "OK"
        print(f"{name:<26} {lines:>5} {tokens:>7}  {flag_str}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
