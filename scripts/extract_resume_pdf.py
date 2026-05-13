#!/usr/bin/env python3
"""
Extract readable text from a resume PDF for pm-interview-prep-coach.

Usage:
  python extract_resume_pdf.py /path/to/resume.pdf
  python extract_resume_pdf.py /path/to/resume.pdf --json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from pypdf import PdfReader


def extract_text(pdf_path: Path) -> dict:
    reader = PdfReader(str(pdf_path))
    pages = []
    for idx, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append(
            {
                "page": idx,
                "text": text.strip(),
                "char_count": len(text.strip()),
            }
        )
    full_text = "\n\n".join(page["text"] for page in pages if page["text"])
    return {
        "file": str(pdf_path),
        "page_count": len(reader.pages),
        "pages": pages,
        "text": full_text.strip(),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf_path", help="Path to the resume PDF")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    pdf_path = Path(args.pdf_path).expanduser().resolve()
    if not pdf_path.exists():
        print(f"ERROR: file not found: {pdf_path}", file=sys.stderr)
        return 1
    if pdf_path.suffix.lower() != ".pdf":
        print(f"ERROR: expected a PDF file: {pdf_path}", file=sys.stderr)
        return 1

    result = extract_text(pdf_path)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("# Resume PDF Extract")
        print(f"file: {result['file']}")
        print(f"page_count: {result['page_count']}")
        print()
        print(result["text"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
