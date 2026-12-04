# Contributing

Most contributions come from teammates who describe a change to their AI assistant, which then
follows the [contribution skill](plugins/odoo-contribute/skills/propose-change/SKILL.md). The
rules below apply whether a person or an assistant writes the change.

## Access

- Team members are added as collaborators and push branches to this repository.
- Anyone else forks the repository and opens the pull request from the fork.
- Branch names: `contrib/<github-login>/<short-topic>`, for example
  `contrib/ali/test-plan-bilingual-invoice`.

## What goes where

- **A fix or improvement to a skill:** edit that skill or its references. Keep the cases it
  already covers.
- **A new skill:** add it to the plugin of the audience that will use it. Update that plugin's
  table in `README.md` and the role table in section 3 of `ANALYSIS.md`.
- **Country-specific knowledge** (a localization, tax, e-invoicing, payroll, social security or
  time-off rule of one country): put it in that country's plugin, for example
  `odoo-tunisia-localization`. The general plugins (`odoo-dev`, `odoo-functional`,
  `odoo-delivery`) stay valid for any country: they say "check the localization" without naming
  one. A first skill for another country starts an `odoo-<country>-localization` plugin
  (agree with a maintainer first, as below).
- **A new plugin:** agree with a maintainer first. Open a draft pull request (or an issue) that
  says who would install it separately and why no existing plugin fits.

## Versions

| Change | Plugin `version` (`plugins/<name>/.claude-plugin/plugin.json`) | Marketplace `version` (`.claude-plugin/marketplace.json`) |
|---|---|---|
| Typo, wording, a clarified example | Patch (1.2.0 → 1.2.1) | Patch |
| New rule, step, scenario or reference in a skill | Minor (1.2.0 → 1.3.0) | Minor |
| New skill in a plugin | Minor | Minor |
| Skill removed or renamed, behaviour that changes what users get | Major (1.2.0 → 2.0.0) | Minor |
| New plugin | Starts at 1.0.0 | Minor |

Bump once per pull request, not once per commit. CI checks that every changed plugin has a higher
version than on `main`.

## Language

- Keep the existing language of the file you edit (`odoo-tunisia-localization` is in French, most other
  skills in English). Write new skills in English unless their users and deliverables are in
  another language.
- Pull request titles and descriptions are in English so that every reviewer can read them.

## Skill descriptions

The `description` in a skill's frontmatter decides when the skill is used. Say what it produces,
list the phrases people actually type (in English and French), and add "Not for …" naming the
other skill when the two could be confused. When you add or rename a skill, add a line to
"Which skill to use" in `README.md`.

## Evals

Each skill can keep realistic test cases in `skills/<name>/evals/<short-scenario>.md`:

```markdown
# <What the scenario checks>

## Prompt
> The request exactly as a colleague would type it.

## Expected result
- What the skill must produce or change.

## Must not
- What would make the answer wrong.
```

Add one with every contribution, and rerun the existing ones of a skill you change.

## Privacy

This repository is public. Never commit client names, tax IDs, bank details, emails, phone numbers,
internal URLs, screenshots or credentials, including in examples, commit messages and PR text. Use
invented data (`Société Exemple SARL`, `compta@example.tn`). `scripts/check_private_data.py` runs
in CI; add `private-data: ok` to a line only for a confirmed false positive.

## Checks

Run before publishing, from the repository root:

```bash
claude plugin validate .
claude plugin validate plugins/<name>
python3 scripts/check_skills.py
python3 -m pytest tests
python3 scripts/check_private_data.py
python3 scripts/check_versions.py origin/main
```

- `check_skills.py` checks that each skill's `name` matches its folder, its description is at most
  1024 characters and says when to use it, SKILL.md is at most 500 lines, every relative link and
  `#anchor` resolves, and the README lists the skill.
- `tests/test_skill_contracts.py` lists the rules that must stay in the skills (for example
  "Never default to the latest version"). If your change removes one on purpose, update the test
  in the same pull request and say why in the description.
- A version-dependent rule states its range and is checked in the source of each version; add it
  to `plugins/odoo-dev/skills/odoo-version/references/version-matrix.md`, and to the checker when
  it can be detected by pattern.
- After changing the checker, run it on Odoo's own addons of each version with `--version` set to
  that version: it must report no error.

The same checks run on every pull request. Each change is then reviewed by the owners listed in
`.github/CODEOWNERS`.
