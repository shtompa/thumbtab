---
name: image-to-markdown
description: Use when analyzing screenshots, diagrams, whiteboards, UI captures, or scanned images to extract structured Markdown once and save vision tokens on follow-up turns. Triggers on "image to markdown", "read this screenshot", "extract text from image", or UI/diagram images.
---

# Image to Markdown

Never re-attach heavy raw images across multiple turns. Convert once into structured Markdown and reference the `.md` file afterward.

## Protocol

1. Prepare the image with the bundled helper inside **this skill's directory** (`<skill-dir>`):
   ```bash
   python3 <skill-dir>/scripts/prep_image.py <image-path> --out <smaller.jpg>
   ```
   - Checks dimensions and file size.
   - Resizes oversized images to max `1200px` wide (via Pillow or macOS `sips` if available) to cut vision tokens.
   - Runs local `tesseract` OCR first if installed (zero vision tokens!).
2. If OCR output already contains everything needed (e.g., plain text/code screenshot), save it directly as `<image-name>.md` and **skip vision**.
3. Otherwise, inspect the **resized** image once and write structured `<image-name>.md`:
   - **Code screenshot** → fenced code block with language tag
   - **Table / grid** → Markdown table
   - **Flowchart / architecture** → Mermaid diagram
   - **UI screenshot** → compact component tree, visible labels, layout notes, key colors/spacing
4. Reference `<image-name>.md` in all subsequent turns instead of re-reading the image.
