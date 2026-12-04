# What an Odoo integrator needs from AI skills

This is the analysis behind the marketplace: how an Odoo project actually runs, what each role in an
integrator company does all week, where time and credibility are lost, and which skill answers which
loss. Every skill in `plugins/` traces back to a row in section 3.

## 1. How an Odoo implementation runs

| Phase | What happens | Typical owner |
|---|---|---|
| Presales | Demo, first scope, budget range | Presales consultant, sales |
| Discovery / analysis | Workshops per business flow, as-is and to-be, requirements | Business analyst, functional consultant |
| Fit-gap and estimate | Each requirement typed Standard / Configuration / Studio / OCA / Custom, with effort | Functional lead, tech lead, PM |
| Design | Functional specification of every gap | Functional consultant |
| Build | Configuration in a test database, custom modules in a repository | Consultant, developer |
| Data migration | Legacy data mapped, cleaned, loaded several times (dry runs) | Consultant + developer |
| Testing | Integration tests, then client UAT on end-to-end flows | QA, consultant, client key users |
| Training | Key users first, then end users | Consultant |
| Cutover and go-live | Data freeze, final loads, opening balances, switch | PM, whole team |
| Hypercare and support | Incidents, small changes, data fixes | Support team |
| Version upgrade | Every one to three years: database upgrade plus porting of every custom module | Developer, PM, QA |

The last row is what makes Odoo different from most ERPs: Odoo ships a major version every year,
maintains only the most recent ones, and changes its developer API every time. An integrator carries
the same client across several versions, so the same people work on 16, 17, 18, 19 and 20 in the same
week.

## 2. Mechanics of Odoo that every skill must respect

- **Everything is an addon.** Models are extended in place (`_inherit`), views are patched by XPath on
  another module's view, data is XML/CSV records with external IDs. A change is rarely local: it lands
  on top of what core, Enterprise, OCA and other custom addons already did.
- **Records with external IDs are data, not code.** `noupdate` data is never rewritten by a module
  update; stored columns survive uninstall; Studio fields (`x_studio_*`) live only in the database.
- **Edition and hosting decide what is possible.** Community vs Enterprise decides which apps exist.
  Odoo Online (SaaS) accepts no custom Python modules at all; Odoo.sh and on-premise do. Online
  databases can also run intermediate versions (for example 18.2) that sit between two majors.
- **The version decides the API.** Verified against the Odoo source of each version (the full matrix
  is in `plugins/odoo-dev/skills/odoo-version/references/version-matrix.md`). The breaks that most
  often produce wrong code:

  | Since | Change |
  |---|---|
  | 17.0 | `attrs=` and `states=` removed from views; `invisible`/`readonly`/`required` take expressions; `name_get` deprecated; `_read_group` new signature; `sale.order` state `done` removed |
  | 18.0 | `<tree>` becomes `<list>`; `<chatter/>`; kanban `t-name="card"`; `aggregator=`; `check_access()`; `self.env._()`; `auth='bearer'`; JS files in `static/src` are modules without the `@odoo-module` header; Hoot for new JS tests (QUnit kept as legacy until 19.0); product `detailed_type` replaced by `type` + `is_storable`; `name_get` removed |
  | 19.0 | `models.Constraint`/`models.Index` (`_sql_constraints` is ignored with a warning); `Domain` objects; `type='jsonrpc'` (`json` is a deprecated alias); `/json/2` external API; XML-RPC/JSON-RPC deprecated (removal planned in 22); `res.users.group_ids`; `Interaction` replaces `publicWidget` |
  | 20.0 | `ir.model.access` and `ir.rule` replaced by one `ir.access` model (`security/ir.access.csv`); OWL 3 (signals); Python 3.12 and PostgreSQL 16 minimum; `check_access_rights` removed |

  Odoo itself provides `odoo-bin upgrade_code` (18.0 and later) to rewrite part of this automatically.

- **Settings have consequences that cannot be undone cheaply.** Fiscal localization and chart of
  accounts, company currency, inventory valuation and costing method, multi-company structure,
  lot/serial tracking, units of measure on products with moves. A consultant who sets them wrong
  creates a data migration, not a settings change.

## 3. Roles, their recurring work, and where it goes wrong

| Role | Recurring work | Where time or credibility is lost | Skill |
|---|---|---|---|
| Developer | Extend models, views, reports, controllers; fix bugs | Code written for the wrong version; positional XPaths that break on update; missing access rights; `sudo()` everywhere; no tests | `odoo-dev:odoo-version`, `odoo-dev:odoo-develop`, `odoo-dev:odoo-guidelines`, `odoo-dev:odoo-web-guidelines` |
| Developer / tech lead | Review merge requests | Reviews that check style but miss version traps, overrides elsewhere, security | `odoo-dev:odoo-review`, `odoo-dev:odoo-security` |
| Developer | Port custom modules to the next version | Done by trial and error, hop skipped, data not migrated, stored fields lost | `odoo-dev:odoo-port-module` |
| Developer / support | Tracebacks, slow screens, broken updates | Guessing instead of reading the log; fixing symptoms in production | `odoo-dev:odoo-debug` |
| Developer | Connect Odoo to other systems | Deprecated XML-RPC in new projects; no idempotency; admin credentials in scripts | `odoo-dev:odoo-integration` |
| Business analyst | Workshops, requirements | Notes that describe today's process, not the need; untestable requirements; missing questions found during build | `odoo-functional:odoo-requirements` |
| Functional consultant / presales | Fit-gap, estimate basis | "Standard" announced but not in the client's version or edition; Studio proposed on Odoo Online limits or where the company forbids it; OCA module that does not exist for the version | `odoo-functional:odoo-fit-gap` |
| Functional consultant | Specify each gap for developers | Specs that leave rules implicit, so the developer guesses and the client rejects | `odoo-functional:odoo-functional-spec` |
| Functional consultant | Configure the database | Settings done in the wrong order; irreversible settings chosen too late; menu paths from another version | `odoo-functional:odoo-configuration` |
| Consultant + developer | Data migration | Load order wrong; no external IDs so reloads duplicate; opening balances that do not reconcile | `odoo-functional:odoo-data-migration` |
| QA / consultant | Test plans, UAT | Tests per screen instead of per flow; no expected accounting result; no regression pack for upgrades | `odoo-delivery:odoo-test-plan` |
| Project manager | Cutover, go-live | Staging copies sending real emails; sequences, lock dates, access rights forgotten; no rollback criteria | `odoo-delivery:odoo-go-live` |
| Support | Ticket triage | Every ticket escalated to a developer; no reproduction; standard bugs fixed in custom code | `odoo-delivery:odoo-support-triage` |
| PM + whole team | Major version upgrade | Started without inventory of custom/OCA modules; tested on screens only; no iteration plan | `odoo-delivery:odoo-upgrade` |
| Consultant on a Tunisian project | Tunisian invoicing, tax and e-invoicing (El Fatoora); payroll and time off next | Local rules mixed into general skills; connector promises nobody tested; credit notes and TND rounding found wrong in UAT | `odoo-tunisia-localization:odoo-tn-accounting-fit-gap` |
| Whole team | Turn lessons learned on projects into better skills | Knowledge stays with the consultant who found it; non-developers do not open pull requests; client data leaks into examples | `odoo-contribute:propose-change` |

## 4. Design principles

1. **Version first.** Every skill resolves the Odoo version (and edition, hosting) before producing
   anything, and never defaults to the latest version. Supported: 16.0 to 20.0.
2. **Evidence over memory.** A verdict, a menu path or an API comes from the client's instance, the
   Odoo documentation of that version, the Odoo source of that version, or the odoo-semantic MCP
   server when it is installed. What could not be checked is labelled unverified.
3. **One project profile shared by every role.** `ODOO_PROJECT.md` at the project root holds version,
   edition, hosting, localizations, Studio and OCA policy and deliverable language, so each skill asks
   once and every company sets its own policy instead of inheriting someone else's.
4. **Deliverables, not advice.** Each skill ends in a concrete artifact (code, matrix, specification,
   checklist, plan) with a definition of done.
5. **The official Odoo rules as the floor.** Odoo publishes skills with its 20.0 source (`skills/`,
   LGPL-3). The developer plugin ships them adapted so that each version-sensitive rule states the
   versions it applies to.
6. **Safety.** Skills never act on a production database, never handle passwords (the user signs in
   themselves), and never run destructive commands without saying so first.
7. **General first, country rules apart.** The developer, functional and delivery skills hold for
   any country and only say which localization to check. Rules that exist in one country (tax,
   e-invoicing, payroll, social security, time off) live in that country's plugin, today
   `odoo-tunisia-localization`.

## 5. Not included, on purpose

- No MCP server, hooks or background automation: skills only, so they install anywhere.
- No company policy (edition, Studio, languages, rates): that lives in each project's `ODOO_PROJECT.md`.
- No effort ratios or day rates: the fit-gap gives the estimate basis, the company applies its own rates.
- No Odoo 15 and older: the API differs too much and Odoo no longer maintains them.
