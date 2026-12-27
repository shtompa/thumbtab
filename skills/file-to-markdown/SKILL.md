---
name: file-to-markdown
description: Use when reading PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx), HTML, CSV, or large JSON files so the agent converts them once into clean, token-efficient Markdown instead of ingesting raw binaries or bloat. Triggers on "convert file to markdown", "read this PDF", "parse docx/xlsx", or large structured files.
---

# File to Markdown

> **Iron Law:** `CONVERT ONCE, CACHE AS .md, AND NEVER RE-READ THE RAW HEAVY FILE.`

## Protocol

1. Run the bundled converter inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/to_markdown.py <input-file> --out <output.md>
   ```
   - Auto-skips if `<output.md>` is newer than `<input-file>` (use `--force` to refresh).
   - Engine order: PDF (`pymupdf4llm` → `markitdown` → `docling` → `pdftotext`), Office (`markitdown` → `docling` → `pandoc` → stdlib XML for `.docx`/`.xlsx`), `.html`/`.csv`/`.tsv`/`.json` (built-in stdlib).
2. If the script reports `NO_CONVERTER`, show the suggested `pip install` command and ask before installing.
3. Read **only** needed headings/line ranges from `<output.md>` (pair with `read-only-needed-lines`).
4. Reference `<output.md>` in every follow-up turn.

## Red Flags — STOP
- Dumping a 50,000-row CSV or 100 KB JSON straight into context.
- Re-converting a file when a fresh `.md` cache already exists.

## Example
- ✅ `to_markdown.py data.json --out data.md` → reads 171-char schema summary (98% fewer tokens).
- ❌ Print the entire 10.4 KB JSON file raw on every turn.
