---
name: error-log-triager
description: Use when analyzing large log files, crash dumps, CI logs, or repeated stack traces to find top root causes quickly without flooding context. Triggers on "triage logs", "analyze error log", "parse stack trace", or huge log files.
---

# Error Log Triager

Never read a 5,000-line log file line by line. Deduplicate and rank error clusters first.

## Protocol

1. Run the bundled triager inside **this skill's directory** (`<skill-dir>`) on the log file (or piped stdin):
   ```bash
   python3 <skill-dir>/scripts/triage_logs.py path/to/app.log --top 10
   ```
   (Timestamps, UUIDs, hex IDs, and line numbers are normalized automatically to group duplicate errors.)
2. Focus on the **top 1–3 highest-count** or **earliest-timestamp** root error clusters — downstream errors are often cascades.
3. Open the exact source file referenced by the top cluster using `read-only-needed-lines`.
4. Only inspect raw log lines around the first occurrence of the winning cluster.

## Output Format

Summarize: **Total error lines**, **Top clusters (count + normalized signature)**, **Likely root cause**, and **Next debug step**.
