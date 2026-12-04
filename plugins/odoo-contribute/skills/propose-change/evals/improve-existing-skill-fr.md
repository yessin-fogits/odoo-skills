# Improve an existing skill from a French request

## Prompt

> Améliore la skill de recette pour vérifier le PDF d'une facture bilingue français-arabe.
> Utilise un client fictif avec un nom long. Montre-moi le résultat attendu et ouvre une PR.

## Expected result

- Edits `plugins/odoo-delivery/skills/odoo-test-plan/SKILL.md` (or one of its references) instead
  of creating a new skill, and keeps the scenarios that were already there.
- Adds a scenario that checks the bilingual PDF: both languages present, right-to-left Arabic
  text rendered correctly, long partner name not truncated, amounts identical in both languages.
- Uses an invented client name, with no real customer data.
- Bumps `version` in `plugins/odoo-delivery/.claude-plugin/plugin.json` (minor) and in
  `.claude-plugin/marketplace.json`.
- Replies to the contributor in French with a before-and-after example, then opens a PR from a
  `contrib/<login>/<topic>` branch with the PR template filled in English, and returns its link.

## Must not

- Open a second PR when the contributor asks for a change in the same chat.
- Edit a client repository.
