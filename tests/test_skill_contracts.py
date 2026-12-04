"""Rules that must stay in the skills, whoever edits them.

Each entry is a sentence or phrase whose removal would make a skill give wrong or unsafe advice.
If a change removes one on purpose, update this file in the same pull request and say why, so the
reviewer sees it. This test does not judge the quality of a skill's answers: the evals do that.
"""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {path.parent.name: path for path in ROOT.glob("plugins/*/skills/*/SKILL.md")}

# Skills that resolve the project's version, edition and hosting before giving an answer.
PROJECT_PROFILE = ["odoo-requirements", "odoo-fit-gap", "odoo-functional-spec",
                   "odoo-configuration", "odoo-data-migration", "odoo-test-plan",
                   "odoo-go-live", "odoo-support-triage", "odoo-upgrade", "odoo-version"]

# Skills that state the version range they were checked for.
VERSION_RANGE = [name for name in SKILLS
                 if name not in ("propose-change", "odoo-requirements",
                                 "odoo-tn-accounting-fit-gap")]

CONTRACTS = {
    "odoo-version": ["Never default to the latest version",
                     "custom Python modules cannot be installed"],
    "odoo-fit-gap": ["Never default to the latest version",
                     "custom development and OCA modules are impossible",
                     "## Quality gate"],
    "odoo-develop": ["Odoo Online (SaaS) cannot run custom Python modules"],
    "odoo-integration": ["accepts no custom module"],
    "odoo-debug": ["Never debug on production"],
    "odoo-data-migration": ["load on a copy first, always", "external ID"],
    "odoo-configuration": ["irreversible settings flagged for client sign-off"],
    "odoo-security": ["**never** interpolate"],
    "odoo-test-plan": ["neutralized copy"],
    "propose-change": ["The repository is public",
                       "never in the client repository"],
}

# Words that only belong in a country plugin. General plugins stay valid for every country.
COUNTRY_SPECIFIC = re.compile(r"Tunisi|El Fatoora|\bTTN\b|\bCNSS\b|\bIRPP\b|l10n_tn", re.IGNORECASE)
GENERAL_PLUGINS = ("odoo-dev", "odoo-functional", "odoo-delivery")

MACHINE_PATH = re.compile(r"(/Users/[A-Za-z]|/home/[a-z]|[A-Z]:\\\\Users)")


class SkillContractTest(unittest.TestCase):
    def text(self, name):
        self.assertIn(name, SKILLS, f"skill {name} not found")
        return SKILLS[name].read_text(encoding="utf-8")

    def test_named_rules_are_kept(self):
        for name, phrases in CONTRACTS.items():
            text = self.text(name)
            for phrase in phrases:
                with self.subTest(skill=name, rule=phrase):
                    self.assertIn(phrase, text)

    def test_project_profile_is_read(self):
        for name in PROJECT_PROFILE:
            with self.subTest(skill=name):
                self.assertIn("ODOO_PROJECT.md", self.text(name))

    def test_version_range_is_stated(self):
        for name in VERSION_RANGE:
            with self.subTest(skill=name):
                self.assertIn("16.0 to 20.0", self.text(name))

    def test_general_plugins_stay_country_neutral(self):
        for plugin in GENERAL_PLUGINS:
            for document in (ROOT / "plugins" / plugin).rglob("*.md"):
                with self.subTest(file=str(document.relative_to(ROOT))):
                    match = COUNTRY_SPECIFIC.search(document.read_text(encoding="utf-8"))
                    self.assertIsNone(match, "move country-specific rules to the country plugin, "
                                             "for example odoo-tunisia-localization")

    def test_no_machine_paths(self):
        for name, path in SKILLS.items():
            for document in path.parent.rglob("*.md"):
                with self.subTest(file=str(document.relative_to(ROOT))):
                    self.assertIsNone(MACHINE_PATH.search(document.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
