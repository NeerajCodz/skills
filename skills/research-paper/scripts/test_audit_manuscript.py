#!/usr/bin/env python3
"""Run with python -m unittest discover -s scripts -p 'test_*.py'."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from audit_manuscript import inspect, load_text


class AuditTests(unittest.TestCase):
    def test_findings_are_advisory_and_line_based(self):
        result = inspect("# Abstract\nTODO: verify citation\nSee Fig. 2 and Table 3.\nAppendix A has details.\n")
        self.assertEqual(result["placeholders"][0]["line"], 2)
        self.assertEqual(result["supplement_or_appendix_mentions"][0]["line"], 4)
        self.assertEqual(result["recognized_headings"][0]["heading"], "Abstract")
        self.assertEqual({(x["type"], x["number"]) for x in result["figure_table_mentions"]}, {("figure", "2"), ("table", "3")})

    def test_docx_paragraph_extraction(self):
        xml = b'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Sample </w:t></w:r><w:r><w:t>text</w:t></w:r></w:p></w:body></w:document>'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.docx"
            with ZipFile(path, "w") as z:
                z.writestr("word/document.xml", xml)
            self.assertEqual(load_text(path), "Sample text")

    def test_ascii_console_handles_unicode(self):
        script = Path(__file__).with_name("audit_manuscript.py")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.md"
            path.write_text("TODO: verify café\n", encoding="utf-8")
            env = dict(os.environ, PYTHONIOENCODING="ascii")
            for options in ([], ["--json"]):
                result = subprocess.run([sys.executable, str(script), str(path), *options], capture_output=True, env=env)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_redacted_cli_omits_excerpts_but_preserves_findings(self):
        script = Path(__file__).with_name("audit_manuscript.py")
        manuscript = "# Methods\nTODO: confidential-zebra\nAppendix confidential-otter\nSee Fig. 7.\n"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.md"
            path.write_text(manuscript, encoding="utf-8")
            raw = subprocess.run([sys.executable, str(script), str(path), "--json"], capture_output=True, text=True, check=True)
            original = json.loads(raw.stdout)
            self.assertIn("confidential-zebra", original["placeholders"][0]["text"])
            redacted = subprocess.run([sys.executable, str(script), str(path), "--json", "--redact"], capture_output=True, text=True, check=True)
            report = json.loads(redacted.stdout)
            self.assertNotIn("confidential-", redacted.stdout)
            self.assertEqual(report["counts"], original["counts"])
            self.assertEqual(report["placeholders"], [{"line": 2}])
            self.assertEqual(report["supplement_or_appendix_mentions"], [{"line": 3}])
            self.assertEqual(report["recognized_headings"], [{"line": 1}])
            self.assertEqual(report["figure_table_mentions"], original["figure_table_mentions"])
            human = subprocess.run([sys.executable, str(script), str(path), "--redact"], capture_output=True, text=True, check=True)
            self.assertNotIn("confidential-", human.stdout)
            self.assertIn('"line": 2', human.stdout)
            self.assertIn('"line": 3', human.stdout)

    def test_cli_json_and_missing_file(self):
        script = Path(__file__).with_name("audit_manuscript.py")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.md"
            path.write_text("# Methods\nWorking text.\n", encoding="utf-8")
            result = subprocess.run([sys.executable, str(script), str(path), "--json"], capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout)["recognized_headings"][0]["heading"], "Methods")
            missing = subprocess.run([sys.executable, str(script), str(path.parent / "missing.txt")], capture_output=True, text=True)
            self.assertEqual(missing.returncode, 2)


if __name__ == "__main__":
    unittest.main()
