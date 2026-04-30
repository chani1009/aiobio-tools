#!/usr/bin/env python3
"""Read a .docx and emit structured JSON for the cardnews skill.

Usage:
    docx_read.py <path-to-docx>

Output: JSON to stdout with:
- path, folder, title_guess
- blocks: [{style, text}] for every non-empty paragraph
- tables: list of [[cell text]] grids
"""
import json
import sys
from pathlib import Path

try:
    from docx import Document
except ImportError:
    print(
        "python-docx is required. Install: pip3 install python-docx",
        file=sys.stderr,
    )
    sys.exit(2)


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: docx_read.py <path-to-docx>", file=sys.stderr)
        sys.exit(2)
    path = Path(sys.argv[1]).expanduser()
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        sys.exit(1)
    if path.suffix.lower() != ".docx":
        print(f"Not a .docx file: {path}", file=sys.stderr)
        sys.exit(1)

    doc = Document(str(path))

    blocks = []
    for p in doc.paragraphs:
        text = p.text.strip()
        if not text:
            continue
        style_name = p.style.name if p.style else "Normal"
        blocks.append({"style": style_name, "text": text})

    tables = []
    for t in doc.tables:
        rows = []
        for row in t.rows:
            rows.append([cell.text.strip() for cell in row.cells])
        tables.append(rows)

    out = {
        "path": str(path.resolve()),
        "folder": str(path.parent.resolve()),
        "title_guess": path.stem,
        "blocks": blocks,
        "tables": tables,
        "stats": {
            "paragraphs": len(blocks),
            "tables": len(tables),
            "total_chars": sum(len(b["text"]) for b in blocks),
        },
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
