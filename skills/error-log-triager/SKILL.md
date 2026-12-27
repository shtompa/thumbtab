---
name: error-log-triager
description: Use when analyzing large log files, crash dumps, CI logs, or repeated stack traces to find top root causes quickly without flooding context. Triggers on "triage logs", "analyze error log", "parse stack trace", or huge log files.
---

# Error Log Triager

> **Iron Law:** `DEDUPLICATE AND RANK ERROR CLUSTERS BEFORE READING RAW LOG LINES.`

## Protocol

1. Run the triager inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/triage_logs.py path/to/app.log --top 10
   ```
   Normalizes timestamps, UUIDs, hex IDs, and numbers automatically (or pipe stdin with `-`).
2. Focus on the **top 1–3 highest-count** or **earliest** error clusters — later errors are often cascades.
3. Open only the referenced source lines using `read-only-needed-lines`.
4. Inspect raw log lines only around the **first** occurrence of the winning cluster.

## Red Flags — STOP
- Reading a 5,000-line log file top to bottom.
- Debugging the last error in the log before checking the earliest root error.

## Output Format & Example
**Total error lines**, **Top clusters (count + signature)**, **Likely root cause**, **Next step**.
- ✅ `[240x] <TS> ERROR req <UUID> db timeout` → checks pool config first.
- ❌ Reads 1,200 repeated timeout lines one page at a time.
