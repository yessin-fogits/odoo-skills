# Odoo Integrator Skills

A Claude Code plugin marketplace for companies that implement Odoo: skills for developers,
functional consultants, business analysts, project managers, QA and support, valid for
**Odoo 16.0 to 20.0**, Community and Enterprise, Odoo Online, Odoo.sh and on-premise.

Why these skills and not others: see [ANALYSIS.md](ANALYSIS.md) (how an Odoo project runs, what
each role does, where time and credibility are lost, and the version changes every skill
respects).

## Install

```bash
claude plugin marketplace add yessin-fogits/odoo-skills
```

```bash
claude plugin install odoo-dev@odoo-integrator-skills
```

```bash
claude plugin install odoo-functional@odoo-integrator-skills
```

```bash
claude plugin install odoo-delivery@odoo-integrator-skills
```

Install only the plugins of your role. Inside a session, `/plugin` does the same.

**If you installed Odoo's own skills** (`odoo-guidelines`, `odoo-web-guidelines`,
`odoo-security`, `odoo-review`, copied from the `skills/` folder of the Odoo 20.0 source into
`~/.claude/skills`, `.claude/skills` or `.agents/skills`), remove those copies after installing
`odoo-dev`. They are written for 20.0 only and would still be offered next to the plugin's
version-aware copies, giving 20.0 rules (`ir.access`, `models.Constraint`, `Domain`) on 16.0 to
19.0 projects.

## Plugins and skills

### `odoo-dev`: developers and tech leads

| Skill | What it produces |
|---|---|
| `odoo-version` | The project's version, edition and hosting; the 16.0 to 20.0 API matrix; a checker that finds code written for another version |
| `odoo-guidelines` | Odoo's official house rules for addon code (outside `static/`), each version-sensitive rule marked with its versions |
| `odoo-web-guidelines` | Odoo's official rules for JavaScript, OWL templates and SCSS, with the OWL 2 / OWL 3, QUnit / Hoot and `publicWidget` / `Interaction` splits |
| `odoo-security` | Odoo's official security audit, adapted to `ir.model.access` + `ir.rule` (16.0-19.0) and `ir.access` (20.0) |
| `odoo-review` | Code review: rules pass, version checker, merits pass, consumers outside the diff |
| `odoo-develop` | A feature built in a custom addon: parent code read, extension point chosen, version-exact code, database safety, tests |
| `odoo-port-module` | Custom addons ported to a new version: `upgrade_code`, checker, overrides and XPaths re-checked, migration scripts |
| `odoo-debug` | Root cause of errors and slowness from evidence, on a copy |
| `odoo-integration` | Integration design and code: XML-RPC/JSON-RPC or JSON-2, webhooks, idempotent upserts, post-commit calls |

### `odoo-functional`: functional consultants and business analysts

| Skill | What it produces |
|---|---|
| `odoo-requirements` | Workshop packs per business flow; atomic requirements with acceptance criteria; questions log |
| `odoo-fit-gap` | Requirements typed Standard / Configuration / Studio / OCA / Third-party addon / Development / Process change, with evidence and estimate basis |
| `odoo-functional-spec` | Specifications of gaps, signed by the client and buildable by a developer |
| `odoo-configuration` | Ordered configuration workbook with irreversible settings flagged and a test per task |
| `odoo-data-migration` | Migration plan, templates with external IDs, opening balances, rehearsals and validation |

### `odoo-delivery`: project managers, QA and support

| Skill | What it produces |
|---|---|
| `odoo-test-plan` | End-to-end scenarios with expected accounting effects, defect log, regression pack, UAT exit criteria |
| `odoo-go-live` | Go/no-go, cutover plan, technical and functional checklists, rollback, hypercare |
| `odoo-support-triage` | Ticket classified, prioritised, routed, with the answer to the user |
| `odoo-upgrade` | Version upgrade project: assessment, path, test cycles with key-figure reconciliation, cutover |

### `odoo-tunisia`: Tunisian invoicing projects

Install with `claude plugin install odoo-tunisia@odoo-integrator-skills`.
Use `odoo-tn-accounting-fit-gap` for a French discovery workshop, an accounting coverage
matrix and an El Fatoora connector assessment. The [fictional distributor case](plugins/odoo-tunisia/skills/odoo-tn-accounting-fit-gap/references/distributeur.md)
includes a partial credit note and five acceptance scenarios.

### `odoo-contribute`: everyone who improves these skills

| Skill | What it produces |
|---|---|
| `propose-change` | A request in English, French, Arabic or Derja turned into a skill or plugin change, tested, and opened or updated as a pull request |

See [Contributing with your AI assistant](#contributing-with-your-ai-assistant).

## Which skill to use

Say it the way you would to a colleague; these are the phrases each skill answers to.

| You say | Skill |
|---|---|
| "Which Odoo version is this?", "ce code marche-t-il en 18 ?" | `odoo-version` |
| "Add a field to the sale order", "développer un module" | `odoo-develop` |
| "Review this MR", "relis ce module" | `odoo-review` |
| "Is this `sudo()` safe?", "audit the security of this addon" | `odoo-security` |
| "I get this traceback", "ça plante", "c'est lent" | `odoo-debug` |
| "Migrate this module to 18", "portage en v19" (code only) | `odoo-port-module` |
| "Connect Odoo to our WMS", "API Odoo", "webhook" | `odoo-integration` |
| "Prepare the sales workshop", "compte rendu d'atelier" | `odoo-requirements` |
| "Is this standard?", "analyse d'écart", "chiffrage" | `odoo-fit-gap` |
| "Write the spec for this gap", "spécification fonctionnelle" | `odoo-functional-spec` |
| "What do we configure first?", "plan de paramétrage" | `odoo-configuration` |
| "Import customers", "reprise de données", "soldes d'ouverture" | `odoo-data-migration` |
| "UAT scenarios", "cahier de recette" | `odoo-test-plan` |
| "Cutover plan", "go/no-go", "mise en production" | `odoo-go-live` |
| "A user reports…", "ticket client" | `odoo-support-triage` |
| "Upgrade the database from 16 to 18", "montée de version" (whole project) | `odoo-upgrade` |
| "Facturation tunisienne", "El Fatoora", "avoir partiel" | `odoo-tn-accounting-fit-gap` |
| "Improve the test-plan skill", "proposer une amélioration" | `propose-change` |

"Migration" alone is ambiguous: a database moving to a new version is `odoo-upgrade`, custom code
moving to a new version is `odoo-port-module`, data coming from another system is
`odoo-data-migration`.

## The project profile

Project implementation skills start by resolving the project's context and offer to save it in
`ODOO_PROJECT.md` at the project root, so no other skill asks again:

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

Company policies (Studio, OCA, language, estimate grid) live here, per project, not in the skills.

## Sources and verification

- Version facts were checked against the Odoo source of each version (stable branch tips of
  16.0 to 19.0 and the 20.0 release), and against the odoo-semantic index. The
  `odoo-version` checker returns no error on Odoo's own addons for each version.
- When the odoo-semantic MCP server is connected, skills use it to verify core code; without it
  they fall back to the local Odoo source, then to the documentation, and say what was not
  verified.

## License

LGPL-3.0 (see `LICENSE` and `COPYING`). The skills `odoo-guidelines`, `odoo-web-guidelines`,
`odoo-security` and `odoo-review` are derived from the `skills/` directory of Odoo 20.0,
Copyright Odoo S.A., LGPL-3, and were modified to state the versions each rule applies to and to
address integrator projects.

## Contributing with your AI assistant

Connect your AI tool to GitHub using your own account. It needs access to read this repository,
push a contribution branch and open a pull request. Team members are added as collaborators and
push branches here; anyone else works from a fork. A maintainer can help set up the connection
once for each teammate.

For Claude Code, add this marketplace and install the contribution plugin:

```bash
claude plugin marketplace add yessin-fogits/odoo-skills
claude plugin install odoo-contribute@odoo-integrator-skills
```

In Claude Code, invoke `/odoo-contribute:propose-change` with your request. Other AI tools that
open this repository read [AGENTS.md](AGENTS.md), which points them to the
[contribution skill](plugins/odoo-contribute/skills/propose-change/SKILL.md). Example:

> Améliore la skill de recette pour vérifier le PDF d’une facture bilingue français-arabe.
> Utilise un client fictif avec un nom long. Montre-moi le résultat attendu et ouvre une PR.

Reply in the same chat to refine the proposal. The assistant updates the same PR and gives you
a link to share with your reviewer. You can also ask for a preview before publishing.

## Contribution rules and checks

Versions, branch names, languages, evals and privacy rules are in [CONTRIBUTING.md](CONTRIBUTING.md).
Every pull request runs plugin validation, a skill check (names, descriptions, size, links), the
script and skill contract tests, a private-data scan and a version check, and is reviewed by the
owners in `.github/CODEOWNERS`.
