---
name: odoo-develop
description: >-
  Implements a feature or a fix in a custom Odoo addon (16.0 to 20.0) the way an integrator's
  senior developer would: read the parent code of the project's version, pick the right
  extension point, write version-exact models, views, security and tests, keep existing
  databases safe, and prove it installs and passes. Use for "add a field to the sale order",
  "create a module for...", "override this method", "customize this view/report", "implement
  this spec/ticket", "développer un module", "ajouter un champ", "surcharger". Not for moving an
  existing addon to a new version (odoo-port-module) or diagnosing an error (odoo-debug).
---

# Develop in an Odoo addon

The work is rarely "write some Python". It is: find exactly what core, Enterprise, OCA and the
other custom addons already do in the project's version, extend it at the right place, and make
sure a database that already holds data survives the update. Follow the steps in order.

## 1. Context and feasibility

- Resolve version, edition and hosting with the `odoo-version` skill.
- **Odoo Online (SaaS) cannot run custom Python modules.** If the project is on Odoo Online,
  stop and say so: the options are configuration, Studio (Enterprise), or moving to Odoo.sh or
  on-premise. Do not write a module that cannot be installed.
- Restate the request as acceptance criteria ("when X, then Y"). If a functional specification
  exists (see the `odoo-functional` plugin), use its criteria. Ask about anything that changes
  the design: which companies, which users, what happens to existing records.

## 2. Read the parent code of the project's version

Never write an override, an XPath or a field reference from memory. For every model, method,
view or template you touch:

- the definition and every extension in the **installed** addons (core, Enterprise, OCA,
  custom): `grep -rn "_inherit = \['\?sale.order" <addons paths>`, `grep -rn "def _prepare_invoice" ...`;
- the full parent view arch and the views that already inherit it
  (`grep -rn 'inherit_id" ref="sale.view_order_form"'`);
- the callers of a method you change (`grep -rn "_prepare_invoice("`).

When the odoo-semantic MCP server is connected, use it first for core code
(`find_override_point`, `model_inspect`, `impact_analysis`, `entity_lookup` with an explicit
`odoo_version`). When neither the source nor the server is available, say that the parent code
was not read and treat the result as a draft.

## 3. Choose the extension point

| Need | Extension point |
|---|---|
| New data on an existing object | `_inherit` the model in your addon; stored field, or computed with complete `@api.depends` |
| Change a behaviour | Override the smallest method that owns it, keep the signature, call `super()`, handle multi-record `self` |
| New business object | New model (`_name`, `_description`), access rights, action, menu, views |
| Change a screen | Inherit the view by XML id, anchor on `name`, never on position |
| Change a printed document | Inherit the QWeb template (`inherit_id` + XPath), never copy it |
| Scheduled processing | `ir.cron` record calling a model method that works in batches and commits nothing itself |
| Rule the client must tune | Configuration (`res.config.settings`, company fields, `ir.config_parameter`) instead of a constant |
| Restrict who sees what | Groups, access rights and record rules, not `invisible` |
| External system | See the `odoo-integration` skill |

Never edit core, Enterprise or OCA files: extend them from your addon (or send the fix upstream).
Prefer one addon per business feature, named for the feature, with the minimal `depends`.

## 4. Write the code for the version

- Follow `odoo-guidelines` (Python, XML, security, tests) and `odoo-web-guidelines` (anything
  under `static/`), reading only the sections that match the files you touch.
- Use the blocks of [references/snippets.md](references/snippets.md) for the project's version:
  manifest, model, constraints, display name, list/form views, groups, access rights, tests.
- Every new model gets access rights in the same change; every stored field on a multi-company
  model is checked against `company_id` (`check_company=True` on relations).

## 5. Keep existing databases safe

The addon will be updated (`-u`) on databases full of data. Before finishing, answer each line:

- **New required field on a table with rows**: give it a default, or fill it in a
  `migrations/<version>/pre-migrate.py` before the constraint is applied.
- **Renamed field or model**: Odoo creates a new empty column and keeps the old one. Move the
  data in a pre-migration script (SQL `ALTER TABLE ... RENAME COLUMN`) or it is lost to users.
- **Changed selection values**: migrate the stored values.
- **New stored computed field on a large table**: the update recomputes every row; on big tables
  create and fill the column in SQL in a pre-migration script.
- **Records in `noupdate="1"` data**: an update will not change them; write a migration script
  if existing databases need the change.
- Bump the manifest version whenever any of the above applies.

## 6. Prove it

1. Tests: one `TransactionCase` test per acceptance criterion, plus the failure cases. Tests must
   fail without the change.
2. Install on a fresh database and run the tests:
   `odoo-bin -c <conf> -d <new_db> -i <addon> --test-enable --stop-after-init`
3. If a copy of a real database is available (neutralized, never production), update on it:
   `odoo-bin -c <conf> -d <copy> -u <addon> --stop-after-init`, and read the log for warnings.
4. `python3 "${CLAUDE_SKILL_DIR}/../odoo-version/scripts/odoo_version_check.py" check <addon>`
   must report no error.
5. Review the diff with the `odoo-review` skill.

If you could not run Odoo (no environment), say exactly which of these steps did not run.

## 7. Hand over

Give: the acceptance criteria and how each is met, the files changed, the deployment steps
(addons to update, migration scripts, settings to change after the update), and what was not
verified.
