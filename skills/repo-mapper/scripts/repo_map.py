#!/usr/bin/env python3
"""Print a compact file -> top-level symbol map for a repository (stdlib only)."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

IGNORE_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
    "__pycache__", "target", "vendor", ".turbo", "coverage", ".cache",
}
DEFAULT_EXTS = {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".java", ".rb"}

PATTERNS: dict[str, list[re.Pattern[str]]] = {
    ".py": [
        re.compile(r"^(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\("),
        re.compile(r"^class\s+([A-Za-z_]\w*)\b"),
    ],
    "js": [
        re.compile(r"^(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s+([A-Za-z_$]\w*)"),
        re.compile(r"^(?:export\s+)?(?:default\s+)?class\s+([A-Za-z_$]\w*)"),
        re.compile(r"^(?:export\s+)?(?:const|let|type|interface)\s+([A-Za-z_$]\w*)\b"),
    ],
    ".go": [
        re.compile(r"^func\s+(?:\([^)]+\)\s*)?([A-Za-z_]\w*)\s*\("),
        re.compile(r"^type\s+([A-Za-z_]\w*)\s+(?:struct|interface)\b"),
    ],
    ".rs": [
        re.compile(r"^(?:pub\s+)?(?:async\s+)?fn\s+([A-Za-z_]\w*)"),
        re.compile(r"^(?:pub\s+)?(?:struct|enum|trait)\s+([A-Za-z_]\w*)"),
    ],
}


def get_patterns(ext: str) -> list[re.Pattern[str]]:
    if ext in {".ts", ".tsx", ".js", ".jsx"}:
        return PATTERNS["js"]
    return PATTERNS.get(ext, [])


def extract_symbols(path: Path, max_symbols: int = 12) -> list[str]:
    pats = get_patterns(path.suffix)
    if not pats:
        return []
    found: list[str] = []
    seen: set[str] = set()
    try:
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            for pat in pats:
                m = pat.match(line)
                if m:
                    sym = m.group(1)
                    if sym not in seen:
                        seen.add(sym)
                        found.append(sym)
                    break
            if len(found) >= max_symbols:
                break
    except OSError:
        return []
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Compact repo symbol map.")
    parser.add_argument("root", nargs="?", default=".", help="Directory to scan.")
    parser.add_argument("--max-files", type=int, default=80)
    parser.add_argument("--ext", default="", help="Comma-separated extensions, e.g. .py,.ts")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    exts = (
        {e.strip() if e.strip().startswith(".") else f".{e.strip()}" for e in args.ext.split(",") if e.strip()}
        if args.ext
        else DEFAULT_EXTS
    )

    files: list[Path] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix not in exts:
            continue
        if any(part in IGNORE_DIRS for part in p.relative_to(root).parts):
            continue
        files.append(p)
        if len(files) >= args.max_files:
            break

    if not files:
        print("No matching source files found.")
        return 0

    for p in files:
        rel = p.relative_to(root)
        syms = extract_symbols(p)
        if syms:
            print(f"{rel}: {', '.join(syms)}")
        else:
            print(f"{rel}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
