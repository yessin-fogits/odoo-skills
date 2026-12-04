---
name: propose-change
description: >-
  Help a teammate contribute to the Odoo Skills marketplace in everyday language. Use to improve or add a skill, change or create a plugin, submit a suggestion as a pull request, or revise an existing contribution after feedback. Accept requests in English, French, Arabic or Tunisian Derja.
---

# Turn team knowledge into a proposed marketplace change

Speak the contributor's language. Explain what a colleague will be able to do with the change. Handle filenames, branches, commits and the pull request (PR) yourself using the connected GitHub integration or authenticated local checkout.

## Understand the contribution

1. Identify the target marketplace from the request or repository context. For the shared upstream use `yessin-fogits/odoo-skills`. If invoked from a client project, work in a separate marketplace checkout or via its GitHub connector.
2. Read the latest default branch, marketplace manifest, README contribution rules and the closest skills. If the contributor references an open PR, inspect its current head, changed files and relevant feedback first.
3. Extract the recurring problem, who encounters it and one example of the desired result. Ask one plain-language question only if a missing detail changes what to build. For “how can we improve this?” give a proposal. For “make this change” prepare the edit. For “open a PR” carry it through publication.

## Choose where the knowledge belongs

| Request | Edit |
|---|---|
| Correct a step, add an exception or improve an example | Edit the existing skill or its linked reference. Preserve the cases it already covers. |
| Teach a distinct task with its own trigger and deliverable | Add `skills/<name>/SKILL.md` under the existing plugin serving that audience. Match the folder and frontmatter name. Describe when to use the skill and what it produces. |
| Improve an existing plugin's packaging or scope | Update the affected plugin manifest, marketplace entry and usage instructions where needed. |
| Create an independently installable collection | Explain who would install it separately. Add its plugin manifest, register its source in the marketplace, include a usable first skill and document installation in the README. |

Follow the repository's versioning and naming conventions. Include a fictional example that shows what success looks like. Keep customer records, payroll documents, internal URLs and credentials out of public commits, PR text and test output. If private material informed a suggestion, rewrite it as a reusable rule with invented data.

## Try it from a colleague's point of view

Use a fresh, realistic prompt and compare the result to the contributor's example. For an edit, also check an existing use case. Confirm linked files resolve and check version-specific claims against the applicable Odoo source. From a checkout run `claude plugin validate .` and `claude plugin validate plugins/<changed-plugin>`. Run relevant script tests when executable behavior changes. With connector-only access, inspect the manifests, paths and frontmatter and report which runtime checks still need a runner.

Show the contributor a short before/after example in their language. State assumptions that a domain reviewer should check. If they requested a draft only, return the proposed changes. If they already requested publication, proceed without asking them to repeat it.

## Open or update the pull request

- Use the contributor's authorized GitHub connection. Check that it supports repository reads, branch writes and PR creation. If it is read-only, use an already authorized repository checkout or fork if available. Otherwise deliver the patch or exact file edits, state which permission is missing, and keep the publication status clear.
- For a new request, branch from the latest default branch. Stage only this contribution, inspect the diff, and publish to the topic branch. For requested revisions, apply the edits on the existing contribution branch. Refresh its head before writing and preserve other people's edits.
- Before creating a PR, check for an open one with the same head and base. Reuse it after retries or follow-up feedback. Summarize the business problem, the example, changes, checks actually run and remaining validation. Use a draft PR if the contributor requested one or a substantive decision is still open.
- Verify the PR URL, destination and changed files. Return the link and a short explanation of what the team should try. Leave merging to the repository's normal review process.
