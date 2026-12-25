"""Offline unit tests for WorldGyan SEO audit suite."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from privacy_checks import protected_artifact, safe_lock_entry

ROOT = Path(__file__).resolve().parent


class AuditTests(unittest.TestCase):
    def test_privacy_boundaries(self):
        self.assertTrue(protected_artifact("seo/.env"))
        self.assertTrue(protected_artifact("seo/key.pem"))
        self.assertFalse(protected_artifact("seo/README.md"))
        self.assertTrue(safe_lock_entry({"inBundle": True}))

    def test_cli_generates_json_and_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            rpt = Path(tmp) / "audit.json"
            proc = subprocess.run([sys.executable, str(ROOT / "run.py"), "--report", str(rpt)],
                                  capture_output=True, text=True, check=False)
            data = json.loads(proc.stdout)
            self.assertIn("checks", data)
            self.assertTrue(rpt.with_suffix(".html").is_file())
