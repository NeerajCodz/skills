# Offline manuscript audit

Run with Python 3.9 or newer; no third-party packages or network access are required:

```bash
python scripts/audit_manuscript.py manuscript.docx
python scripts/audit_manuscript.py manuscript.md --json
python scripts/audit_manuscript.py manuscript.md --json --redact
python -m unittest discover -s scripts -p 'test_*.py'
```

The script accepts UTF-8 Markdown, plain text, and DOCX. It flags some placeholder text and supplement mentions, lists certain recognizable headings, and counts figure/table references. It never changes input files. Exit status 0 means the file was read, not that the manuscript passed peer review or is publication-ready; status 2 indicates an input/read error. Findings are heuristic and require human review. DOCX paragraph indices are not published line numbers; numbering fields, drawings, footnotes and other structures may not be extracted. It does not validate citations, cross-references, figures, statistics, reporting standards, ethical approvals, data availability or journal rules.

The audit runs locally and does not upload manuscript text. By default, findings include excerpts of matching lines and headings; handle saved output as confidential manuscript material. `--redact` omits those excerpts while retaining their line or paragraph indices and counts in human-readable and JSON output. It is not full anonymization: counts, figure or table identifiers, file paths, errors, shell history, and other information can still be sensitive. Review output and the handling of any logs before sharing.
