## Problem

<!-- What goes wrong today, and who runs into it (developer, consultant, QA, support…). -->

## Example

<!-- One realistic request a colleague would type, and the result they should get.
     Invented data only: this repository is public. -->

## Changes

<!-- Skills, references and manifests changed, and why each one. -->

## Checks run

- [ ] `claude plugin validate .` and `claude plugin validate plugins/<name>`
- [ ] `python3 scripts/check_skills.py`
- [ ] `python3 -m pytest tests` (includes the skill contract tests)
- [ ] `python3 scripts/check_private_data.py`
- [ ] Eval saved or updated in `skills/<name>/evals/`
- [ ] Plugin and marketplace versions bumped
- [ ] README skill table and `ANALYSIS.md` section 3 updated (new or renamed skill)

## For the domain reviewer

<!-- Assumptions an Odoo expert should confirm: versions, editions, localization, accounting effects. -->
