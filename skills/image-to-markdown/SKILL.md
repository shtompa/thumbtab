---
name: image-to-markdown
description: Use when analyzing screenshots, diagrams, whiteboards, UI captures, or scanned images to extract structured Markdown once and save vision tokens on follow-up turns. Triggers on "image to markdown", "read this screenshot", "extract text from image", or UI/diagram images.
---

# Image to Markdown

> **Iron Law:** `EXTRACT TO .md ONCE — NEVER RE-ATTACH RAW HIGH-RES IMAGES ACROSS TURNS.`

## Protocol

1. Prep the image with the helper inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/prep_image.py <image-path> --out <smaller.jpg>
   ```
   - Checks size, downscales only if wider than `1200px` (never upscales), and tries local `tesseract` OCR first (zero vision tokens).
2. If OCR captures all needed text/code, save it directly as `<image-name>.md` and **skip vision**.
3. Otherwise inspect the **resized** image once and write structured `<image-name>.md`:
   - **Code** → fenced block with language | **Table** → Markdown table
   - **Diagram** → Mermaid | **UI** → component tree, labels, layout, colors
4. Reference `<image-name>.md` on all later turns.

## Red Flags — STOP
- Sending an uncropped 4K screenshot repeatedly during a multi-turn fix.
- Skipping local OCR when the image is plain text or code.

## Example
- ✅ Resize → run OCR / single vision pass → save `screen.md` → code from `screen.md`.
- ❌ Re-upload `screen.png` in 4 follow-up messages while tweaking CSS.
