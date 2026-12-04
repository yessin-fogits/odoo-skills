import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = (Path(__file__).resolve().parents[1] / "plugins/odoo-dev/skills"
           / "odoo-version/scripts/odoo_version_check.py")


class VersionCoverageTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.addon("custom", "1.0", "<tree/>")

    def addon(self, name, version, view):
        path = self.root / name
        path.mkdir()
        (path / "__manifest__.py").write_text(repr({"version": version}))
        (path / "view.xml").write_text(view)

    def check(self, *args):
        return subprocess.run([sys.executable, str(CHECKER), "check", str(self.root), *args],
                              capture_output=True, text=True)

    def test_default_preserves_json_contract(self):
        result = self.check("--json")
        self.assertEqual(result.returncode, 0)
        self.assertIsNone(json.loads(result.stdout)[0]["target"])

    def test_strict_reports_partial_coverage(self):
        self.addon("known", "18.0.1.0.0", "<list/>")
        result = self.check("--strict", "--json")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(len(json.loads(result.stdout)), 2)
        self.assertIn("1 addon(s) checked, 1 skipped", result.stderr)

    def test_override_scans_unversioned_addon(self):
        self.assertEqual(self.check("--strict", "--version", "17.0").returncode, 0)
        result = self.check("--strict", "--version", "18.0")
        self.assertEqual(result.returncode, 1)
        self.assertIn("tree_view", result.stdout)

    def test_findings_take_precedence_over_skips(self):
        self.addon("broken", "18.0.1.0.0", "<tree/>")
        self.assertEqual(self.check("--strict").returncode, 1)
