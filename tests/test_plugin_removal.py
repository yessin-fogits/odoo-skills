"""Exercise plugin removal and rename checks against committed Git trees."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts/check_versions.py"


class PluginRemovalTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q")
        self.plugin = self.root / "plugins/old"
        self.manifest = self.plugin / ".claude-plugin/plugin.json"
        self.manifest.parent.mkdir(parents=True)
        self.manifest.write_text('{"version":"1.0.0"}')
        (self.plugin / "skills").mkdir()
        (self.plugin / "skills/example.md").write_text("Example skill")
        self.marketplace = self.root / ".claude-plugin/marketplace.json"
        self.marketplace.parent.mkdir()
        self.write_marketplace("1.0.0", "old")
        self.commit()

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def commit(self):
        self.git("add", "-A")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.com",
                 "commit", "-qm", "Fixture")

    def write_marketplace(self, version, *plugins):
        entries = [{"name": name, "source": f"./plugins/{name}"} for name in plugins]
        self.marketplace.write_text(json.dumps({"version": version, "plugins": entries}))

    def check(self, expected_code, expected_message):
        self.commit()
        result = subprocess.run([sys.executable, str(CHECKER), "HEAD^"], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected_code, result.stdout + result.stderr)
        self.assertIn(expected_message, result.stdout)

    def test_manifest_deleted_while_skills_remain(self):
        self.manifest.unlink()
        self.write_marketplace("1.1.0")
        self.check(1, "plugins/old")

    def test_deleted_folder_still_listed(self):
        shutil.rmtree(self.plugin)
        self.write_marketplace("1.1.0", "old")
        self.check(1, "marketplace")

    def test_complete_removal(self):
        shutil.rmtree(self.plugin)
        self.write_marketplace("1.1.0")
        self.check(0, "Removed or renamed: old")

    def test_rename_with_identical_manifest(self):
        self.plugin.rename(self.root / "plugins/new")
        self.write_marketplace("1.1.0", "new")
        self.check(0, "Removed or renamed: old")
