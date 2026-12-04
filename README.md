# Odoo Integrator Skills

![Odoo Integrator Skills by Yessin Montassar, with the Fogits and Odoo logos](assets/odoo-integrator-skills.webp)

**By [Yessin Montassar](https://github.com/yessin-fogits) at [Fogits](https://www.fogits.com/)**

A Claude Code marketplace for teams implementing **Odoo 16.0–20.0** across Community and Enterprise, on Odoo Online, Odoo.sh, and on-premise. Each skill guides your assistant through one job, from preparing a discovery workshop to reviewing an addon or planning a cutover.

[Install](#install) · [Find a skill](#which-skill-to-use) · [Follow an example](#how-skills-work-together) · [Contribute](#contributing-with-your-ai-assistant)

## Install

Add the marketplace once. Then install the plugin for your role. For example, a functional consultant can run these two commands in a terminal.

```bash
claude plugin marketplace add yessin-fogits/odoo-skills
claude plugin install odoo-functional@odoo-integrator-skills
```

For another role, replace `odoo-functional` in the second command with a plugin from the table below. You can install several plugins. Inside Claude Code, use `/plugin` to manage them.

| If you work on… | Install this plugin |
| --- | --- |
| Discovery, configuration, and data migration | [odoo-functional](#functional-consulting) |
| Addon development and code review | [odoo-dev](#development) |
| QA, project delivery, and support | [odoo-delivery](#delivery-and-support) |
| Improving the team's skills and plugins | [odoo-contribute](#team-contributions) |

**Clients in Tunisia.** Add [odoo-tunisia-localization](#odoo-for-tunisian-companies) next to your role's plugin. It holds
everything specific to Tunisian companies, so the general plugins stay valid for every country.

**Try it.** With `odoo-functional` installed, ask *« Prépare un atelier pour comprendre comment le client traite les retours de marchandises. »* The requirements skill helps you prepare workshop questions and capture requirements with acceptance criteria.

<details>
<summary>Already using skills copied from Odoo 20.0?</summary>

After installing `odoo-dev`, check `~/.claude/skills`, `.claude/skills`, and `.agents/skills` for copies of `odoo-guidelines`, `odoo-web-guidelines`, `odoo-security`, and `odoo-review` from the Odoo 20.0 source. Remove those duplicate copies so Claude selects the version-aware plugin skills. The upstream copies apply 20.0 rules even when you work on an older release.

</details>

## Which skill to use

Choose a request that sounds like yours. Open the skill name to read its workflow.

### Functional consulting

| Ask your assistant | Skill | What you get |
| --- | --- | --- |
| “Prepare the sales workshop.” | [`odoo-requirements`](plugins/odoo-functional/skills/odoo-requirements/SKILL.md) | Workshop pack, requirements, acceptance criteria, and open questions |
| « Est-ce standard ou faut-il développer ? » | [`odoo-fit-gap`](plugins/odoo-functional/skills/odoo-fit-gap/SKILL.md) | A decision per requirement, with evidence and a basis for estimation |
| “Write the functional spec for this gap.” | [`odoo-functional-spec`](plugins/odoo-functional/skills/odoo-functional-spec/SKILL.md) | A specification ready for client sign-off and developer handoff |
| « Que doit-on paramétrer en premier ? » | [`odoo-configuration`](plugins/odoo-functional/skills/odoo-configuration/SKILL.md) | An ordered workbook with irreversible settings flagged and a test per task |
| “Import customers and opening balances.” | [`odoo-data-migration`](plugins/odoo-functional/skills/odoo-data-migration/SKILL.md) | Import templates, external IDs, rehearsal steps, and reconciliation checks |

### Development

| Ask your assistant | Skill | What you get |
| --- | --- | --- |
| « Ce code marche-t-il en 18 ? » | [`odoo-version`](plugins/odoo-dev/skills/odoo-version/SKILL.md) | Project version, edition, hosting, and checks for incompatible APIs |
| “Which Odoo conventions apply to this model?” | [`odoo-guidelines`](plugins/odoo-dev/skills/odoo-guidelines/SKILL.md) | Version-specific coding rules for addon code outside `static/` |
| “Which OWL and frontend test conventions apply?” | [`odoo-web-guidelines`](plugins/odoo-dev/skills/odoo-web-guidelines/SKILL.md) | Rules for JavaScript, OWL templates, SCSS, and frontend tests |
| “Review access rights on this addon.” | [`odoo-security`](plugins/odoo-dev/skills/odoo-security/SKILL.md) | An audit using the access model for the target release |
| « Relis ce module. » | [`odoo-review`](plugins/odoo-dev/skills/odoo-review/SKILL.md) | Review findings covering conventions, version mismatches, and affected callers |
| “Add a field to the sale order.” | [`odoo-develop`](plugins/odoo-dev/skills/odoo-develop/SKILL.md) | A custom-addon implementation and tests for the target version |
| “Port this addon to 19.” | [`odoo-port-module`](plugins/odoo-dev/skills/odoo-port-module/SKILL.md) | Ported code with overrides, XPaths, and migration scripts checked |
| « Ça plante à la confirmation de commande. » | [`odoo-debug`](plugins/odoo-dev/skills/odoo-debug/SKILL.md) | A diagnosis based on evidence from a project copy |
| “Connect Odoo to our warehouse system.” | [`odoo-integration`](plugins/odoo-dev/skills/odoo-integration/SKILL.md) | An integration design and code covering APIs, webhooks, and safe retries |

### Delivery and support

| Ask your assistant | Skill | What you get |
| --- | --- | --- |
| « Prépare le cahier de recette. » | [`odoo-test-plan`](plugins/odoo-delivery/skills/odoo-test-plan/SKILL.md) | End-to-end scenarios, expected accounting effects, and UAT exit criteria |
| “Plan our production cutover.” | [`odoo-go-live`](plugins/odoo-delivery/skills/odoo-go-live/SKILL.md) | Go/no-go criteria, cutover and rollback steps, and post-launch support |
| « Un client signale ce problème. » | [`odoo-support-triage`](plugins/odoo-delivery/skills/odoo-support-triage/SKILL.md) | A prioritised ticket, an owner or route, and a response to the user |
| “Upgrade our database from 16 to 18.” | [`odoo-upgrade`](plugins/odoo-delivery/skills/odoo-upgrade/SKILL.md) | A project plan covering rehearsals, key-figure reconciliation, and cutover |

For migration requests, say **what is moving**. An existing Odoo database uses `odoo-upgrade`, a custom addon's code uses `odoo-port-module`, and records from another system use `odoo-data-migration`.

### Team contributions

| Ask your assistant | Skill | What you get |
| --- | --- | --- |
| « زيد مثال متاع فاتورة بالعربي والفرنسي في skill متاع recette. » | [`propose-change`](plugins/odoo-contribute/skills/propose-change/SKILL.md) | A skill or plugin change proposed in a pull request for team review |

## Country plugins

General skills work for any country and only tell you to check the localization. What is specific
to one country lives in that country's plugin.

### Odoo for Tunisian companies

Install with `claude plugin install odoo-tunisia-localization@odoo-integrator-skills`.

**Upgrading from `odoo-tunisia`?** The plugin has a new name. To switch an existing installation, run these commands in order. If you installed it with `--scope project` or `--scope local`, use the same scope for uninstall and install.

```bash
claude plugin uninstall odoo-tunisia@odoo-integrator-skills
claude plugin marketplace update odoo-integrator-skills
claude plugin install odoo-tunisia-localization@odoo-integrator-skills
```

| Ask your assistant | Skill | What you get |
| --- | --- | --- |
| « Prépare un atelier sur la facturation tunisienne et El Fatoora. » | [`odoo-tn-accounting-fit-gap`](plugins/odoo-tunisia-localization/skills/odoo-tn-accounting-fit-gap/SKILL.md) | A French workshop guide, accounting coverage matrix, and connector assessment |

The [fictional distributor case](plugins/odoo-tunisia-localization/skills/odoo-tn-accounting-fit-gap/references/distributeur.md) includes a partial credit note and five acceptance scenarios.

Next in this plugin: payroll (CNSS, IRPP), time off and other Tunisian HR rules, withholding tax and the
other tax declarations. Use [`propose-change`](#team-contributions) to add one.

## How skills work together

Suppose a distributor needs to issue a partial credit note. A consultant can carry the same case through three steps.

1. Use `odoo-requirements` to document when staff issue the credit note and how they know it is correct.
2. Give those acceptance criteria to `odoo-fit-gap` to decide what is standard, what is configuration and what needs development in the client's version.
3. Give the agreed criteria and any remaining gaps to `odoo-test-plan` to build a UAT scenario with expected results.

For a Tunisian client, add `odoo-tn-accounting-fit-gap` at step 2 to cover what the local rules and the El Fatoora connector must demonstrate.

### The project profile

Implementation skills can reuse `ODOO_PROJECT.md` in the client project's root. Save the agreed context there so colleagues working on the same implementation use the same version and policy choices.

```markdown
# Odoo project

- Odoo version: 18.0
- Edition: Enterprise
- Hosting: Odoo.sh
- Localization(s): l10n_fr
- Studio allowed: no
- OCA modules allowed: yes
- Deliverable language: French
```

## Contributing with your AI assistant

Install `odoo-contribute` and connect your assistant to GitHub with your own account. It needs permission to read this repository, push a branch, and open a pull request. Team collaborators can push branches here. External contributors can use a fork.

In Claude Code, run `/odoo-contribute:propose-change` with a request in English, French, Arabic, or Derja. For example, a teammate could ask the following.

> Améliore la skill de recette pour vérifier le PDF d’une facture bilingue français-arabe. Utilise un client fictif avec un nom long. Montre-moi le résultat attendu et ouvre une PR.

Continue in the same chat to update the pull request. You can also ask for a preview first. Other assistants working in this repository can follow [AGENTS.md](AGENTS.md). The [contribution guide](CONTRIBUTING.md) covers review, versioning, evaluations, privacy, and CI checks.

## Sources and verification

Version-specific guidance draws on Odoo source for 16.0–19.0 stable branches, the 20.0 release, and the odoo-semantic index. The repository's version checker was tested on Odoo's own addons. During project work, skills use the connected odoo-semantic MCP server, local Odoo source, or documentation, and identify what they could verify. The [project analysis](ANALYSIS.md) explains the role coverage and version choices.

## License

The skills are distributed under [LGPL-3.0](LICENSE). See also [COPYING](COPYING). The four skills `odoo-guidelines`, `odoo-web-guidelines`, `odoo-security`, and `odoo-review` derive from the Odoo 20.0 source, copyright Odoo S.A., and adapt its guidance for integrator projects and multiple versions.
