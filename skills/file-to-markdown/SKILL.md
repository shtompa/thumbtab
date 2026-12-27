---
name: file-to-markdown
description: Use when reading PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx), HTML, CSV, or large JSON files so the agent converts them once into clean, token-efficient Markdown instead of ingesting raw binaries or bloat. Triggers on "convert file to markdown", "read this PDF", "parse docx/xlsx", or large structured files.
---

# File to Markdown

Convert heavy files into clean Markdown **once**, cache the `.md` on disk, and read only the sections you need.

## Protocol

1. Run the bundled converter inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/to_markdown.py <input-file> --out <output.md>
   ```
   - Skips re-conversion automatically if `<output.md>` is newer than `<input-file>` (pass `--force` to regenerate).
   - Auto-selects the best installed engine:
     - `.pdf`: `pymupdf4llm` → `markitdown` → `docling` → `pdftotext`
     - `.docx`/`.pptx`/`.xlsx`: `markitdown` → `docling` → `pandoc` → stdlib XML extractor (`.docx`/`.xlsx`)
     - `.html`/`.csv`/`.tsv`/`.json`: built-in zero-dependency Python stdlib converter
2. If the script reports a missing converter for a complex PDF/Office file, show the suggested 1-line install command (`pip install pymupdf4llm` or `pip install markitdown`) and ask before installing.
3. Read **only** the relevant headings/line ranges from `<output.md>` (pair with `read-only-needed-lines`).
4. In all follow-up turns, reference `<output.md>` — never re-parse the raw binary file.
