#!/usr/bin/env python3
"""Convert PDF, Office, HTML, CSV/TSV, and JSON files into clean, token-efficient Markdown."""
from __future__ import annotations

import argparse
import csv
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from html.parser import HTMLParser
from pathlib import Path


class SimpleHTMLToMD(HTMLParser):
    SKIP_TAGS = {"script", "style", "noscript", "svg", "head"}

    def __init__(self) -> None:
        super().__init__()
        self.skip_depth = 0
        self.out: list[str] = []
        self.href: str | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in {"p", "div", "section", "article", "tr", "br"}:
            self.out.append("\n")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "pre":
            self.out.append("\n```\n")
        elif tag == "code":
            self.out.append("`")
        elif tag == "a":
            self.href = dict(attrs).get("href")
            self.out.append("[")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS and self.skip_depth:
            self.skip_depth -= 1
            return
        if self.skip_depth:
            return
        if tag == "pre":
            self.out.append("\n```\n")
        elif tag == "code":
            self.out.append("`")
        elif tag == "a":
            self.out.append(f"]({self.href})" if self.href else "]")
            self.href = None
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6", "p"}:
            self.out.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.skip_depth:
            self.out.append(html.unescape(data))

    def get_markdown(self) -> str:
        text = "".join(self.out)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


def has_pkg(name: str) -> bool:
    return importlib.util.find_spec(name) is not None


def convert_html(path: Path) -> tuple[str, str]:
    parser = SimpleHTMLToMD()
    parser.feed(path.read_text(encoding="utf-8", errors="ignore"))
    return parser.get_markdown(), "stdlib-html"


def convert_csv(path: Path, max_rows: int = 30) -> tuple[str, str]:
    delim = "\t" if path.suffix.lower() == ".tsv" else ","
    with path.open("r", encoding="utf-8", errors="ignore", newline="") as f:
        rows = list(csv.reader(f, delimiter=delim))
    if not rows:
        return "_Empty table_\n", "stdlib-csv"
    header = rows[0]
    body = rows[1 : max_rows + 1]
    lines = [
        f"_Rows: {max(0, len(rows) - 1)} | Columns: {len(header)}_",
        "",
        "| " + " | ".join(c.replace("|", "\\|") for c in header) + " |",
        "| " + " | ".join("---" for _ in header) + " |",
    ]
    for r in body:
        padded = r + [""] * (len(header) - len(r))
        lines.append("| " + " | ".join(c.replace("|", "\\|") for c in padded[: len(header)]) + " |")
    if len(rows) - 1 > max_rows:
        lines.append(f"\n_... truncated ({len(rows) - 1 - max_rows} more rows omitted) ..._")
    return "\n".join(lines) + "\n", "stdlib-csv"


def summarize_json(obj: object, depth: int = 0) -> object:
    if depth >= 3:
        return f"<{type(obj).__name__}>"
    if isinstance(obj, dict):
        items = list(obj.items())[:25]
        out = {k: summarize_json(v, depth + 1) for k, v in items}
        if len(obj) > 25:
            out["..."] = f"+{len(obj) - 25} more keys"
        return out
    if isinstance(obj, list):
        if not obj:
            return []
        sample = summarize_json(obj[0], depth + 1)
        return [sample, f"... ({len(obj)} items total)"] if len(obj) > 1 else [sample]
    if isinstance(obj, str) and len(obj) > 120:
        return obj[:120] + "..."
    return obj


def convert_json(path: Path, max_raw_chars: int = 4000) -> tuple[str, str]:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    if len(raw) <= max_raw_chars:
        return f"```json\n{raw.strip()}\n```\n", "stdlib-json"
    data = json.loads(raw)
    summary = json.dumps(summarize_json(data), indent=2)
    return (
        f"_Compact JSON schema summary (original: {len(raw)} chars)_\n\n```json\n{summary}\n```\n",
        "stdlib-json-summary",
    )


def convert_docx_stdlib(path: Path) -> tuple[str, str]:
    with zipfile.ZipFile(path) as zf:
        xml_bytes = zf.read("word/document.xml")
    root = ET.fromstring(xml_bytes)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    paras: list[str] = []
    for p in root.findall(".//w:p", ns):
        texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
        if texts:
            paras.append("".join(texts).strip())
    return "\n\n".join(paras) + "\n", "stdlib-docx-xml"


def convert_xlsx_stdlib(path: Path, max_rows: int = 30) -> tuple[str, str]:
    with zipfile.ZipFile(path) as zf:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            sroot = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            shared = ["".join(el.itertext()) for el in sroot.findall(".//{*}si")]
        sheets = sorted(n for n in zf.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
        parts: list[str] = []
        for sname in sheets:
            root = ET.fromstring(zf.read(sname))
            rows: list[list[str]] = []
            for row in root.findall(".//{*}row")[: max_rows + 1]:
                vals: list[str] = []
                for c in row.findall("{*}c"):
                    t = c.attrib.get("t", "")
                    v_el = c.find("{*}v")
                    val = v_el.text if (v_el is not None and v_el.text) else ""
                    if t == "s" and val.isdigit() and int(val) < len(shared):
                        val = shared[int(val)]
                    vals.append(val.replace("|", "\\|"))
                if any(vals):
                    rows.append(vals)
            parts.append(f"## {Path(sname).stem}")
            if rows:
                cols = max(len(r) for r in rows)
                norm = [r + [""] * (cols - len(r)) for r in rows]
                parts.append("| " + " | ".join(norm[0]) + " |")
                parts.append("| " + " | ".join("---" for _ in range(cols)) + " |")
                for r in norm[1:]:
                    parts.append("| " + " | ".join(r) + " |")
            else:
                parts.append("_Empty sheet_")
        return "\n\n".join(parts) + "\n", "stdlib-xlsx-xml"


def convert_with_optional(path: Path) -> tuple[str, str] | None:
    ext = path.suffix.lower()
    if ext == ".pdf" and has_pkg("pymupdf4llm"):
        import pymupdf4llm  # type: ignore
        return pymupdf4llm.to_markdown(str(path)), "pymupdf4llm"
    if has_pkg("markitdown"):
        from markitdown import MarkItDown  # type: ignore
        res = MarkItDown().convert(str(path))
        return res.text_content, "markitdown"
    if has_pkg("docling"):
        from docling.document_converter import DocumentConverter  # type: ignore
        res = DocumentConverter().convert(str(path))
        return res.document.export_to_markdown(), "docling"
    if ext == ".pdf" and shutil.which("pdftotext"):
        proc = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, check=True)
        return proc.stdout, "pdftotext"
    if ext in {".docx", ".pptx", ".odt"} and shutil.which("pandoc"):
        proc = subprocess.run(["pandoc", str(path), "-t", "gfm"], capture_output=True, text=True, check=True)
        return proc.stdout, "pandoc"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a file into clean, token-efficient Markdown.")
    parser.add_argument("input", help="Path to source file")
    parser.add_argument("--out", default="", help="Optional output .md path (enables caching)")
    parser.add_argument("--force", action="store_true", help="Re-convert even if cached .md is newer")
    parser.add_argument("--max-chars", type=int, default=8000, help="Warn if stdout output exceeds this size")
    args = parser.parse_args()

    src = Path(args.input).expanduser().resolve()
    if not src.is_file():
        print(f"ERROR: file not found: {src}", file=sys.stderr)
        return 1

    out_path = Path(args.out).expanduser().resolve() if args.out else None
    if out_path and out_path.is_file() and not args.force:
        if out_path.stat().st_mtime >= src.stat().st_mtime:
            print(f"cached={out_path} chars={out_path.stat().st_size} (skipped; use --force to refresh)")
            return 0

    ext = src.suffix.lower()
    result: tuple[str, str] | None = None
    if ext in {".html", ".htm"}:
        result = convert_html(src)
    elif ext in {".csv", ".tsv"}:
        result = convert_csv(src)
    elif ext == ".json":
        result = convert_json(src)
    elif ext in {".md", ".txt", ".log"}:
        result = (src.read_text(encoding="utf-8", errors="ignore"), "plain-text")
    else:
        result = convert_with_optional(src)
        if result is None and ext == ".docx":
            result = convert_docx_stdlib(src)
        elif result is None and ext == ".xlsx":
            result = convert_xlsx_stdlib(src)

    if result is None:
        print(
            f"NO_CONVERTER: install one of `pip install pymupdf4llm` (fast PDFs) or "
            f"`pip install markitdown` (PDF/Word/Excel/PowerPoint) to convert '{ext}' files.",
            file=sys.stderr,
        )
        return 2

    md_text, engine = result
    if out_path:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md_text, encoding="utf-8")
        print(f"engine={engine} out={out_path} chars={len(md_text)} est_tokens~{round(len(md_text)/4)}")
        return 0

    if len(md_text) > args.max_chars:
        print(
            f"[warning: output is {len(md_text)} chars (~{round(len(md_text)/4)} tokens); "
            f"prefer --out <file.md> and read sections only]",
            file=sys.stderr,
        )
        print(md_text[: args.max_chars] + "\n\n... (truncated) ...")
    else:
        print(md_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
