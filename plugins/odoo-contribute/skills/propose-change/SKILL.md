---
name: propose-change
description: >-
  Help a teammate contribute to the Odoo Skills marketplace in everyday language: improve or add a skill, change or create a plugin, turn a lesson learned into a pull request, or revise an open contribution after review. Accepts English, French, Arabic or Tunisian Derja. Use for "improve the test-plan skill", "add a skill for…", "améliorer la skill", "proposer une amélioration", "ajouter une skill", "corriger la skill de recette", "zid skill", "badel fi skill". Not for pull requests on client projects or custom Odoo addon code.
---

# Turn team knowledge into a proposed marketplace change

Talk with the contributor in their language. Explain what a colleague will be able to do once the change is merged. Handle files, branches, commits and the pull request (PR) yourself through the connected GitHub integration or an authenticated local checkout.

Only use this skill for changes to the skills marketplace itself. If the request is about a client's addons, configuration or database, use the relevant `odoo-dev`, `odoo-functional` or `odoo-delivery` skill instead.

## 1. Understand the contribution

1. Find the target repository. In a checkout, read it from `git remote get-url origin`, or `upstream` when `origin` is a fork. Otherwise use the repository named in the README's install command. Use `yessin-fogits/odoo-skills` only when neither is available, and say so. If you were invoked from a client project, work in a separate checkout of the marketplace or through its GitHub connector, never in the client repository.
2. Read the latest default branch: `CONTRIBUTING.md`, `.claude-plugin/marketplace.json`, the README skill tables, `ANALYSIS.md` and the skills closest to the request. If the contributor mentions an open PR, read its current head, changed files and review comments first.
3. Extract the recurring problem, who runs into it and one example of the desired result. Ask one plain-language question only if a missing detail changes what you will build. For "how can we improve this?" give a proposal. For "make this change" prepare the edit. For "open a PR" carry it through to publication.

## 2. Choose where the knowledge belongs

| Request | Edit |
|---|---|
| Correct a step, add an exception or improve an example | Edit the existing skill or its linked reference. Keep the cases it already covers. |
| Teach a distinct task with its own trigger and deliverable | Add `skills/<name>/SKILL.md` under the existing plugin for that audience. Match the folder name and the frontmatter `name`. The description says what the skill produces, when to use it (with the phrases people actually type, in English and French) and, if it could be confused with another skill, when not to use it. |
| Add a rule that only applies in one country (tax, e-invoicing, payroll, time off) | Put it in that country's plugin (for example `odoo-tunisia-localization`), not in a general skill. General skills stay valid for every country. |
| Improve an existing plugin's packaging or scope | Update the plugin manifest, the marketplace entry and the usage instructions. |
| Create an independently installable plugin | Needs a maintainer's agreement first (see `CONTRIBUTING.md`). Open a **draft** PR that explains who would install it separately and why an existing plugin does not fit. Include its plugin manifest, its marketplace entry, one usable first skill and installation instructions in the README. |

Then update everything a new or renamed skill touches, in the same PR:

- the skill table of its plugin in `README.md`;
- the role table in section 3 of `ANALYSIS.md` (every skill traces back to a row there);
- `version` in the plugin's `.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json`, following the rules in `CONTRIBUTING.md`.

**Language.** Talk to the contributor in their language, but keep the existing language of the file you edit (for example, `odoo-tunisia-localization` skills are in French, most others in English). Write a new skill in English unless its users and deliverables are in another language. Write the PR title and description in English so every reviewer can read them, and add a short summary in the contributor's language if they asked for one.

**Privacy.** The repository is public. Keep client names, tax IDs (matricule fiscal), bank details, emails, phone numbers, internal URLs, screenshots and credentials out of files, commit messages, PR text and test output. If private material inspired the change, rewrite it as a general rule with invented data (for example "Société Exemple SARL").

## 3. Try it from a colleague's point of view

1. Write a realistic prompt that a colleague would type, and check the skill's result against the contributor's example. For an edit, also check one case the skill already handled.
2. Save that prompt and the expected result as `skills/<name>/evals/<short-scenario>.md` (format in `CONTRIBUTING.md`), so reviewers and later contributors can rerun it.
3. Check that every linked file exists and that version-specific claims match the Odoo source of each version they mention.
4. From a checkout, run `claude plugin validate .`, `claude plugin validate plugins/<changed-plugin>`, `python3 scripts/check_skills.py`, `python3 -m pytest tests` (it includes the skill contract tests) and `python3 scripts/check_private_data.py`. If a contract test fails because the change removes a rule on purpose, update `tests/test_skill_contracts.py` and explain why in the PR. With connector-only access, read the manifests, paths and frontmatter yourself and say that CI will run the rest.

Show the contributor a short before-and-after example in their language. List the assumptions a domain expert should check. If they asked for a draft only, return the proposed changes. If they already asked you to publish, go ahead without asking again.

## 4. Open or update the pull request

- Use the contributor's own GitHub connection. Check that it can read the repository, push a branch and open a PR. Collaborators push branches to the repository; everyone else pushes to their fork. If the connection is read-only and no authorized checkout or fork is available, deliver the exact file edits, say which permission is missing, and say clearly that nothing was published.
- For a new request, branch from the latest default branch as `contrib/<github-login>/<short-topic>`. Stage only this contribution and read the diff before pushing. For a requested revision, commit on the existing contribution branch: fetch its latest head first and keep other people's edits.
- Before creating a PR, look for an open one with the same head and base, and reuse it after retries or follow-up feedback. Fill in the repository's PR template: the problem, the example, the changes, the checks actually run and what a domain expert should verify. Open a draft PR if the contributor asked for one, if it adds a plugin, or if a real decision is still open.
- Check the PR's link, target branch and changed files. Give the contributor the link and one sentence on what the team should try. Leave merging to the repository's normal review.
