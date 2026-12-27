#!/usr/bin/env python3
"""Run a command and emit compact, token-efficient output (stdlib only)."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys

ERROR_RE = re.compile(
    r"(error|fail|failed|exception|traceback|assertion|panic|fatal|syntaxerror|typeerror)",
    re.IGNORECASE,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compact wrapper for noisy CLI commands.")
    parser.add_argument("--max-lines", type=int, default=40, help="Max output lines to keep.")
    parser.add_argument("cmd", nargs=argparse.REMAINDER, help="Command after --")
    args = parser.parse_args()

    cmd = args.cmd[1:] if args.cmd and args.cmd[0] == "--" else args.cmd
    if not cmd:
        print("Usage: compact_run.py [--max-lines N] -- <command> [args...]", file=sys.stderr)
        return 2

    proc = subprocess.run(cmd, capture_output=True, text=True)
    combined = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip("\n")
    lines = [ln for ln in combined.splitlines() if ln.strip()]

    print(f"exit={proc.returncode} lines={len(lines)}")
    if not lines:
        return proc.returncode

    if len(lines) <= args.max_lines:
        print("\n".join(lines))
        return proc.returncode

    if proc.returncode == 0:
        head = min(8, args.max_lines // 2)
        tail = args.max_lines - head
        print("\n".join(lines[:head]))
        print(f"... ({len(lines) - args.max_lines} lines omitted) ...")
        print("\n".join(lines[-tail:]))
        return 0

    # On failure, prioritize error lines + tail summary
    keep_idx: list[int] = []
    seen: set[int] = set()
    for i, ln in enumerate(lines):
        if ERROR_RE.search(ln):
            for j in range(max(0, i - 1), min(len(lines), i + 2)):
                if j not in seen:
                    seen.add(j)
                    keep_idx.append(j)
        if len(keep_idx) >= args.max_lines - 8:
            break
    for i in range(max(0, len(lines) - 8), len(lines)):
        if i not in seen:
            seen.add(i)
            keep_idx.append(i)

    keep_idx = sorted(keep_idx)[: args.max_lines]
    print(f"[compressed: showing {len(keep_idx)}/{len(lines)} lines]")
    prev = -2
    for idx in keep_idx:
        if idx > prev + 1 and prev >= 0:
            print("...")
        print(lines[idx])
        prev = idx
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
