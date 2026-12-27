#!/usr/bin/env python3
"""Inspect, optionally downscale, and run local OCR on an image to save vision tokens."""
from __future__ import annotations

import argparse
import importlib.util
import shutil
import struct
import subprocess
import sys
from pathlib import Path


def png_size(data: bytes) -> tuple[int, int] | None:
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return w, h
    return None


def gif_size(data: bytes) -> tuple[int, int] | None:
    if len(data) >= 10 and data[:6] in {b"GIF87a", b"GIF89a"}:
        w, h = struct.unpack("<HH", data[6:10])
        return w, h
    return None


def detect_size(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()[:64]
    return png_size(data) or gif_size(data)


def resize_image(src: Path, dst: Path, max_width: int) -> str | None:
    if importlib.util.find_spec("PIL") is not None:
        from PIL import Image  # type: ignore
        with Image.open(src) as img:
            if img.width > max_width:
                ratio = max_width / float(img.width)
                img = img.resize((max_width, max(1, int(img.height * ratio))))
            dst.parent.mkdir(parents=True, exist_ok=True)
            img.save(dst, quality=85)
        return "pillow"
    if shutil.which("sips"):
        dims = detect_size(src)
        if dims and max(dims) <= max_width:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            return "copy-no-upscale"
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        subprocess.run(["sips", "-Z", str(max_width), str(dst)], capture_output=True, check=False)
        return "sips"
    return None


def run_ocr(path: Path, max_chars: int = 2000) -> str | None:
    if not shutil.which("tesseract"):
        return None
    proc = subprocess.run(["tesseract", str(path), "stdout", "--psm", "6"], capture_output=True, text=True)
    if proc.returncode != 0:
        return None
    text = proc.stdout.strip()
    if len(text) > max_chars:
        text = text[:max_chars] + "\n... (OCR truncated) ..."
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Prepare an image for low-token Markdown extraction.")
    parser.add_argument("image", help="Path to image file")
    parser.add_argument("--out", default="", help="Optional resized output image path")
    parser.add_argument("--max-width", type=int, default=1200, help="Max width in px when resizing")
    parser.add_argument("--skip-ocr", action="store_true", help="Skip local tesseract OCR check")
    args = parser.parse_args()

    src = Path(args.image).expanduser().resolve()
    if not src.is_file():
        print(f"ERROR: image not found: {src}", file=sys.stderr)
        return 1

    dims = detect_size(src)
    dim_str = f"{dims[0]}x{dims[1]}" if dims else "unknown"
    print(f"file={src.name} bytes={src.stat().st_size} size={dim_str}")

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        engine = resize_image(src, out_path, args.max_width)
        if engine:
            print(f"resized={out_path} engine={engine} bytes={out_path.stat().st_size}")
        else:
            print("resize=skipped (neither Pillow nor sips available)")

    if not args.skip_ocr:
        ocr_text = run_ocr(src)
        if ocr_text is None:
            print("ocr=unavailable (install tesseract for zero-token local text extraction)")
        elif not ocr_text:
            print("ocr=empty")
        else:
            print("ocr_text:\n" + ocr_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
