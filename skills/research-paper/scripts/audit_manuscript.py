#!/usr/bin/env python3
"""Find common manuscript hygiene issues. Findings are leads, not verdicts.

Works offline with UTF-8 .md/.txt and simple .docx files, using only Python's
standard library. Text boxes, captions stored as fields, footnotes, endnotes,
images, equations, and non-text content may not be represented faithfully.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|FIXME|XXX)\b|\[\s*(?:insert|citation needed|reference needed)[^\]]*\]", re.I)
SUPPLEMENT = re.compile(r"\b(?:supplement(?:ary)?(?:\s+(?:material|information|file|table|figure))?|appendi(?:x|ces))\b", re.I)
FIGURE = re.compile(r"\b(?:fig(?:ure)?\.?|table)\s+(\d+[a-z]?)\b", re.I)
SECTION_NAMES = ("abstract", "introduction", "methods", "results", "discussion", "conclusion", "references")


def load_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        with ZipFile(path) as archive:
            root = ET.fromstring(archive.read("word/document.xml"))
        return "\n".join("".join(node.text or "" for node in paragraph.iter(W + "t")) for paragraph in root.iter(W + "p"))
    if path.suffix.lower() not in {".md", ".txt"}:
        raise ValueError("Supported formats are .docx, .md and .txt")
    return path.read_text(encoding="utf-8-sig")


def inspect(text: str, redact: bool = False) -> dict:
    lines = text.splitlines()
    placeholders = [{"line": i, "text": line.strip()[:240]} for i, line in enumerate(lines, 1) if PLACEHOLDER.search(line)]
    supplements = [{"line": i, "text": line.strip()[:240]} for i, line in enumerate(lines, 1) if SUPPLEMENT.search(line)]
    # Explicit heading-like lines only. Missing sections are not necessarily errors.
    headings = []
    for i, line in enumerate(lines, 1):
        candidate = re.sub(r"^\s*(?:#+\s*|\d+(?:\.\d+)*[.)]?\s+)", "", line).strip(" :")
        if len(candidate) <= 70 and candidate.lower() in SECTION_NAMES:
            headings.append({"line": i, "heading": candidate})
    if redact:
        # Remove source excerpts, including the original heading spelling.
        # Line/paragraph indices and aggregate metadata remain informative.
        placeholders = [{"line": item["line"]} for item in placeholders]
        supplements = [{"line": item["line"]} for item in supplements]
        headings = [{"line": item["line"]} for item in headings]
    markers = Counter(("figure" if m.group(0).lower().startswith("fig") else "table", m.group(1)) for m in FIGURE.finditer(text))
    return {
        "counts": {"lines": len(lines), "words_approximate": len(text.split())},
        "placeholders": placeholders,
        "supplement_or_appendix_mentions": supplements,
        "recognized_headings": headings,
        "figure_table_mentions": [{"type": kind, "number": number, "mentions": count} for (kind, number), count in sorted(markers.items())],
        "limitations": ["Checks are heuristic and may miss or misidentify content.", "DOCX line numbers are extracted paragraph indices, not manuscript line numbers.", "References, cross-references, captions, accessibility, statistics, data availability, figure axes and journal compliance require human verification.", "Section names and order vary by discipline and document type."],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("--json", action="store_true", help="write structured findings to stdout")
    parser.add_argument("--redact", action="store_true", help="omit matched manuscript excerpts from findings")
    args = parser.parse_args(argv)
    try:
        report = inspect(load_text(args.manuscript), redact=args.redact)
    except (OSError, KeyError, ValueError, BadZipFile, ET.ParseError) as error:
        print(f"Could not read manuscript: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=True))
    else:
        print(f"Approximate words: {report['counts']['words_approximate']}; extracted lines: {report['counts']['lines']}")
        for key in ("placeholders", "supplement_or_appendix_mentions", "recognized_headings", "figure_table_mentions"):
            print(f"\n{key.replace('_', ' ').title()} ({len(report[key])}):")
            for item in report[key]:
                print("  " + json.dumps(item, ensure_ascii=True))
        print("\nLimitations:")
        for limitation in report["limitations"]:
            print("  - " + limitation)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
