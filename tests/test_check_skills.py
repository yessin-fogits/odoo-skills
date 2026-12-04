from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts/check_skills.py"

GOOD = """---
name: demo-skill
description: >-
  Produces a demo. Use for "make a demo", "démo".
---

# Demo

See [the reference](references/notes.md#details).
"""


class CheckSkillsTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.skill = self.root / "plugins/demo/skills/demo-skill"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "references/notes.md").write_text("# Notes\n\n## Details\n")
        (self.root / "README.md").write_text("| `demo-skill` | A demo |\n")

    def check(self, skill_md):
        (self.skill / "SKILL.md").write_text(skill_md)
        return subprocess.run([sys.executable, str(CHECKER), str(self.root)],
                              capture_output=True, text=True)

    def test_accepts_a_valid_skill(self):
        result = self.check(GOOD)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_rejects_name_that_differs_from_folder(self):
        result = self.check(GOOD.replace("name: demo-skill", "name: demo"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("must equal the folder name", result.stdout)

    def test_rejects_description_without_trigger(self):
        result = self.check(GOOD.replace('Use for "make a demo", "démo".', "Makes demos."))
        self.assertEqual(result.returncode, 1)
        self.assertIn("must say when to use", result.stdout)

    def test_rejects_long_description_and_file(self):
        long = GOOD.replace("Produces a demo.", "x" * 1100) + "line\n" * 500
        result = self.check(long)
        self.assertIn("characters (at most 1024)", result.stdout)
        self.assertIn("lines (at most 500)", result.stdout)

    def test_rejects_broken_links_and_anchors(self):
        result = self.check(GOOD + "\n[a](references/missing.md) [b](references/notes.md#nope)\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing file 'references/missing.md'", result.stdout)
        self.assertIn("missing heading 'references/notes.md#nope'", result.stdout)

    def test_ignores_links_in_code(self):
        result = self.check(GOOD + "\n```\n[x](nowhere.md)\n```\n`[y](nowhere.md)`\n")
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_requires_skill_in_readme(self):
        (self.root / "README.md").write_text("Nothing here\n")
        result = self.check(GOOD)
        self.assertIn("README.md does not list `demo-skill`", result.stdout)


if __name__ == "__main__":
    unittest.main()
