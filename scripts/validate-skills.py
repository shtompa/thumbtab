#!/usr/bin/env python3
"""Validate all skills in skills/*/SKILL.md for structure, gates, links, scripts, and token budgets."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TRIGGER_RE = re.compile(r"\b(use when|use before|use at|use during)\b", re.IGNORECASE)
SKILL_REF_RE = re.compile(r"(?:pair with|use|with)\s+`([a-z0-9]+(?:-[a-z0-9]+)+)`")
ALLOWED_NON_SKILL_REFS = {
    "no-upscale", "dry-run", "max-lines", "min-score", "aria-label",
    "aria-live", "focus-visible", "frozen-lockfile", "max-warnings",
    "continue-on-error", "upgrade-all", "non-concurrent", "red-green",
    "copy-no-upscale", "snake-case", "camel-case", "file-to-md", "image-to-md",
}
WARN_TOKENS = 650
HARD_MAX_TOKENS = 900
WARN_LINES = 80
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
    parser = argparse.ArgumentParser(description="Validate skills and bundled helper scripts.")
    parser.add_argument("--strict", action="store_true", help="Fail on quality-gate warnings too.")
    parser.add_argument("--skip-script-run", action="store_true", help="Skip running --help on scripts.")
    args = parser.parse_args()

    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory not found", file=sys.stderr)
        return 1

    dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not dirs:
        print("ERROR: no skill directories found", file=sys.stderr)
        return 1

    valid_names = {d.name for d in dirs}
    errors: list[str] = []
    warnings: list[str] = []
    total_tokens = 0
    script_count = 0

    for d in dirs:
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        est_tokens = round(len(text) / 4)
        total_tokens += est_tokens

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
        elif not TRIGGER_RE.search(desc):
            warnings.append(f"{d.name}: description missing explicit trigger phrase (Use when/before/at/during)")
        if not body.strip():
            errors.append(f"{d.name}: empty SKILL.md body")

        # Quality gates
        if "> **Iron Law:**" not in body:
            (errors if args.strict else warnings).append(f"{d.name}: missing '> **Iron Law:**' gate")
        if "## Red Flags" not in body:
            (errors if args.strict else warnings).append(f"{d.name}: missing '## Red Flags' section")
        if est_tokens > HARD_MAX_TOKENS:
            errors.append(f"{d.name}: ~{est_tokens} tokens exceeds hard cap ({HARD_MAX_TOKENS})")
        elif est_tokens > WARN_TOKENS:
            warnings.append(f"{d.name}: ~{est_tokens} tokens (recommended <= {WARN_TOKENS})")
        if len(lines) > WARN_LINES:
            warnings.append(f"{d.name}: {len(lines)} lines (recommended <= {WARN_LINES})")

        # Script path hygiene & cross-skill refs
        for lineno, line in enumerate(lines, 1):
            if "scripts/" in line and "<skill-dir>/scripts/" not in line and "into `scripts/`" not in line:
                errors.append(f"{d.name}:{lineno}: script path should use '<skill-dir>/scripts/'")
        for m in SKILL_REF_RE.finditer(body):
            ref = m.group(1)
            if ref not in valid_names and ref not in ALLOWED_NON_SKILL_REFS:
                warnings.append(f"{d.name}: check backticked ref `{ref}`")

        # Bundled Python helpers
        for script in sorted((d / "scripts").glob("*.py")) if (d / "scripts").is_dir() else []:
            script_count += 1
            try:
                compile(script.read_text(encoding="utf-8"), str(script), "exec")
            except SyntaxError as exc:
                errors.append(f"{d.name}: syntax error in {script.name}: {exc}")
                continue
            if not args.skip_script_run:
                proc = subprocess.run(
                    [sys.executable, str(script), "--help"],
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                if proc.returncode != 0:
                    errors.append(f"{d.name}: {script.name} --help failed (exit {proc.returncode})")

    avg_tokens = round(total_tokens / len(dirs))
    print(f"Checked {len(dirs)} skills, {script_count} scripts (~{total_tokens} total tokens, ~{avg_tokens} avg/skill).")
    for w in warnings:
        print(f"  WARN: {w}")
    for e in errors:
        print(f"  ERROR: {e}", file=sys.stderr)

    if errors:
        print(f"FAILED with {len(errors)} error(s).", file=sys.stderr)
        return 1
    if args.strict and warnings:
        print(f"FAILED (--strict) with {len(warnings)} warning(s).", file=sys.stderr)
        return 1
    print("OK: all skills valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
