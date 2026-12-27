#!/usr/bin/env python3
"""Deduplicate and rank error lines from large log files (stdlib only)."""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter

ERROR_RE = re.compile(
    r"(error|exception|fatal|panic|traceback|critical|failed|timeout|segfault)",
    re.IGNORECASE,
)
NORMALIZERS = [
    (re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?\b"), "<TS>"),
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "<UUID>"),
    (re.compile(r"\b0x[0-9a-f]+\b", re.I), "<HEX>"),
    (re.compile(r"\b\d{4,}\b"), "<NUM>"),
]


def normalize(line: str) -> str:
    out = line.strip()
    for pat, repl in NORMALIZERS:
        out = pat.sub(repl, out)
    return out[:180]


def main() -> int:
    parser = argparse.ArgumentParser(description="Cluster and rank error lines in logs.")
    parser.add_argument("logfile", nargs="?", default="-", help="Log file path, or - for stdin.")
    parser.add_argument("--top", type=int, default=10, help="Number of top clusters to show.")
    args = parser.parse_args()

    if args.logfile == "-":
        lines = sys.stdin.read().splitlines()
    else:
        with open(args.logfile, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.read().splitlines()

    counts: Counter[str] = Counter()
    total_errors = 0
    for ln in lines:
        if ERROR_RE.search(ln):
            total_errors += 1
            counts[normalize(ln)] += 1

    print(f"lines={len(lines)} error_lines={total_errors} unique_clusters={len(counts)}")
    for i, (sig, cnt) in enumerate(counts.most_common(args.top), 1):
        print(f"{i}. [{cnt}x] {sig}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
