# Odoo 16.0 to 20.0: what changes between versions

Every row was checked against the Odoo source of each version (latest commit of each stable
branch, and the 20.0 release). "Since" is the first version where the new form is required or
available. When a row says *deprecated*, the old form still works with a warning in that version;
*removed* means it fails or is silently ignored.

Builds older than the stable tip can lack late backports. When a project runs an old 16.0 or 17.0
build and a row matters, confirm in that build's source (`grep -rn "<symbol>" odoo/`).

## Runtime

| Version | Python (min to max declared) | PostgreSQL min | Notes |
|---|---|---|---|
| 16.0 | 3.7 to 3.12 | not declared in `release.py` | `odoo-bin` commands: `server shell scaffold populate neutralize db deploy cloc obfuscate start` |
| 17.0 | 3.10 to 3.14 | not declared | same commands as 16.0 |
| 18.0 | 3.10 to 3.14 | not declared | adds `odoo-bin upgrade_code` |
| 19.0 | 3.10 to 3.14 | 13 | adds `odoo-bin module`, `i18n`, `help` |
| 20.0 | 3.12 to 3.14 | 16 | adds `odoo-bin duplicate`; `populate` command removed |

Config: `longpolling_port` exists in 16.0 and 17.0 as the old name of `gevent_port`; from 18.0 only
`gevent_port` exists.

## Python and ORM

| Topic | 16.0 | 17.0 | 18.0 | 19.0 | 20.0 |
|---|---|---|---|---|---|
| Record display name | `name_get()` | override `_compute_display_name` (`name_get` deprecated) | `_compute_display_name` (`name_get` removed) | same | same |
| Search on display name | `_rec_names_search` | same | same | same | same |
| Grouped reads in code | `_read_group(domain, fields, groupby, ..., lazy)` returns dicts | `_read_group(domain, groupby, aggregates)` returns tuples | same | same | same |
| Public `read_group` | old signature | old signature | old signature | old signature | `read_group(domain, groupby, aggregates, ...)` |
| Access checks | `check_access_rights(op)` + `check_access_rule(op)` | same | `check_access(op)`, `has_access(op)`, `_filtered_access(op)` (old ones deprecated) | same | old ones removed |
| Field aggregation | `group_operator='sum'` | same | `aggregator='sum'` | same | same |
| SQL constraints | `_sql_constraints = [(name, sql, msg)]` | same | same | `_name_check = models.Constraint('CHECK(...)', msg)`; `models.Index`, `models.UniqueIndex`; `_sql_constraints` **ignored with a warning** | same |
| Domains | lists; combine with `odoo.osv.expression.AND/OR` | same | same | `from odoo.fields import Domain`; `Domain(...) & Domain(...)`; `expression` deprecated | same |
| SQL wrapper | parameters only | `from odoo.tools import SQL` | same | same | same |
| Translation in Python | `from odoo import _`; `_("text %s", value)`; lazy: `_lt` | same | `self.env._("text %s", value)`; lazy: `LazyTranslate` | same | same |
| Recordset `grouped()` | not available | available | available | available | available |
| `@api.readonly` | not available | not available | available | available | available |
| Groups field on users, menus, views, window and server actions | `groups_id` | `groups_id` | `groups_id` | `group_ids` | `group_ids` |
| Users of a group (`res.groups`) | `users` | `users` | `users` | `user_ids` (and `all_user_ids`) | same |
| Group grouping in the user form | `category_id` (`ir.module.category`) | same | same | `privilege_id` (`res.groups.privilege`, which has the `category_id`) | same |
| Access rights data | `ir.model.access` (`security/ir.model.access.csv`) + `ir.rule` records | same | same | same | one model `ir.access`, file `security/ir.access.csv`, columns `id,name,model_id,group_id/id,operation,domain` |
| Cron `numbercall` | exists | exists | removed | removed | removed |
| Product type (stock) | `detailed_type` (`consu`, `service`, `product`) | same | `type` (`consu`, `service`, `combo`) + `is_storable` boolean | same | adds `store_by` (`untracked`, `quantity`, `lot`, `serial`) on top of `is_storable` |
| `sale.order` states | `draft sent sale done cancel` | `draft sent sale cancel` (+ `locked` boolean) | same | same | same |

`@api.private` (blocks RPC on a public method name) is present on the stable tips of all five
versions, but was a late addition on the older ones: on 16.0 to 18.0 prefer the `_` prefix unless
the project's build is confirmed to have it.

## Views and XML data

| Topic | 16.0 | 17.0 | 18.0 | 19.0 | 20.0 |
|---|---|---|---|---|---|
| Conditional attributes | `attrs="{'invisible': [...]}"`, `states="draft"` | `invisible="state != 'draft'"`, `readonly="..."`, `required="..."`; `attrs`/`states` removed | same | same | same |
| Hide a list column | `attrs="{'column_invisible': ...}"` | `column_invisible="..."` | same | same | same |
| List view root | `<tree>`, `view_mode` `tree,form` | same | `<list>`, `view_mode` `list,form` | same | same |
| Chatter | `<div class="oe_chatter">` with message fields | same | `<chatter/>` (the old div no longer renders) | same | same |
| Kanban card template | `t-name="kanban-box"` | same | `t-name="card"` (`kanban-box` deprecated) | `card` only | same |
| `groups` on menus/views/actions data | `<field name="groups_id" eval="[(4, ref('...'))]"/>` | same | same | `<field name="group_ids" .../>` | same |
| Security records in XML | `ir.rule` records | same | same | same | `ir.access` records |

## Controllers and external API

| Topic | 16.0 | 17.0 | 18.0 | 19.0 | 20.0 |
|---|---|---|---|---|---|
| JSON route type | `type='json'` | same | same | `type='jsonrpc'` (`json` deprecated alias) | same |
| JSON-2 routes | no | no | no | `type='json2'` | same |
| Bearer authentication | no | no | `auth='bearer'` (API key) | same | same, with `bearer_scope` |
| External API | XML-RPC `/xmlrpc/2/object`, JSON-RPC `/jsonrpc` | same | same | adds `POST /json/2/<model>/<method>` with an API key (`Authorization: Bearer <key>`); XML-RPC and JSON-RPC deprecated (removal planned in 22.0) and served by the auto-installed `rpc` addon; `api_doc` addon documents the API | same |

## JavaScript and front end

| Topic | 16.0 | 17.0 | 18.0 | 19.0 | 20.0 |
|---|---|---|---|---|---|
| OWL | 2.x | 2.x | 2.x | 2.x | 3 (signals: `signal`, `computed`, `proxy`, `effect`) |
| ES module header | `/** @odoo-module **/` required on files that `import`/`export` | same | not needed under `static/src` and `static/tests` | not needed | not needed |
| Website/portal JS | `publicWidget` | same | same | `Interaction` classes (`@web/public/interaction`) | `Interaction` |
| JS unit tests | QUnit | QUnit | Hoot (`@odoo/hoot`); QUnit kept for legacy tests | same | Hoot only |
| Escaping helpers | | | `htmlEscape` | adds the `` markup`...` `` tagged template | same |

## Tests

| Topic | 16.0 | 17.0 | 18.0 | 19.0 | 20.0 |
|---|---|---|---|---|---|
| Form helper import | `from odoo.tests import Form` | same | same | same | same |
| `BaseCommon` base class | on recent builds | yes | yes | yes | yes |
| `allow_inherited_tests_method` | no | no | yes | yes | yes |
| Tour step `expectUnloadPage` | no | no | yes | yes | yes |
| Demo data generation | `_populate_factories` + `odoo-bin populate` | same | `odoo-bin populate` | `odoo-bin populate` | `populate/` blueprint XML records |

## Automatic code rewriting shipped by Odoo

`odoo-bin upgrade_code --addons-path=<path> --from <old> --to <new> [--dry-run]` (18.0 and later)
runs best-effort rewrite scripts; `--script <name>` runs one. Scripts in the 20.0 source:

| Script | Rewrites |
|---|---|
| `17.5-01-tree-to-list` | `<tree>` to `<list>`, `view_mode` |
| `18.1-00-sql-constraint` | `_sql_constraints` to `models.Constraint` |
| `18.1-02-route-jsonrpc` | `type='json'` to `type='jsonrpc'` |
| `18.2-00-l10n-translate` | translation calls in localization code |
| `18.5-00-deprecated-properties`, `18.5-00-domain-dynamic-dates` | properties fields, dynamic dates in domains |
| `19.1-00-t-call` | `t-call` usage |
| `19.3-00-base64-in-xml` | base64 values in XML data |
| `19.4-00-ir-access` | `ir.model.access.csv` and `ir.rule` to `ir.access` |
| `19.5-00-tuple-rec_names_search` | `_rec_names_search` to a tuple |
| `owl3-migration` | OWL 2 to OWL 3 JavaScript |

The scripts only do the mechanical part. Run them from the target version's source, then review
the diff and run the checker and the tests.
