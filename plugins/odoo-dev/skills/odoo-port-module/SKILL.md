---
name: odoo-port-module
description: >-
  Ports custom Odoo addons from one major version to another (16.0 to 20.0, one or several
  versions at once): inventory and dependency order, Odoo's own upgrade_code rewrites, the
  manual API changes per version, overrides and XPaths re-checked against the new parent code,
  migration scripts for the data, and proof on an upgraded copy of the database. Use for
  "migrate this module to 18", "port our addons from 16 to 19", "upgrade custom modules",
  "migration de modules", "portage en v19". Not for the whole database upgrade project with test
  cycles and cutover (odoo-upgrade) or importing legacy data (odoo-data-migration).
---

# Port custom addons to a new Odoo version

The database is upgraded by Odoo (Enterprise: upgrade.odoo.com or Odoo.sh) or by OpenUpgrade
(Community). The custom code is the integrator's job, and it fails in three ways: APIs that
changed, parent code that moved under an override or an XPath, and data that was not migrated.
This skill handles all three. For the project side of an upgrade (planning, test cycles,
cutover) see `odoo-delivery:odoo-upgrade`.

## 1. Inventory

- Source and target versions; every addon in scope with its `depends`. Port in dependency
  order (an addon after everything it depends on).
- For each dependency outside the project, check it exists in the target version: core and
  Enterprise modules are renamed, merged or removed between versions (check the target source,
  or `check_module_exists` / `describe_module` on the odoo-semantic MCP server when connected);
  an OCA module must have a branch for the target version in its OCA repository, and its
  maturity there matters. A missing dependency is a blocker to report before porting anything.
- Addons that are no longer needed because the target version does it in standard: list them
  for the functional team instead of porting them.

## 2. Mechanical rewrite

- Target 18.0 or later: run Odoo's rewrite scripts from the **target version's source**, on a
  branch, then read the diff:
  `odoo-bin upgrade_code --addons-path=<custom addons> --from <source> --to <target> --dry-run`
  and without `--dry-run` once the list looks right. The scripts available are listed in the
  `odoo-version` matrix (tree to list, SQL constraints, JSON routes, `ir.access`, OWL 3, ...).
  They cover what changed from 17.5 on, not the 16.0 to 17.0 changes.
- Crossing 17.0 (`attrs`/`states` removal): convert by hand with
  [references/attrs-conversion.md](references/attrs-conversion.md). There is no official script.
- Set the manifest version to the target series (`18.0.1.0.0`, keeping your own numbering after
  the series).

## 3. Version checker

```bash
python3 "${CLAUDE_SKILL_DIR}/../odoo-version/scripts/odoo_version_check.py" check <addons> --version <target>
```

Fix every `ERROR`; judge every `WARNING`. Repeat until there is no error.

## 4. Manual pass (what no tool catches)

For each hop crossed (16 to 17, 17 to 18, ...), read the matching rows of the `odoo-version`
matrix, then:

- **Overrides.** For every method that overrides a core, Enterprise or OCA method, read the parent
  in the source version and in the target version. Signature, return value, and where the
  behaviour now lives can all change; an override of a method that no longer exists is silently
  dead code. Adapt or move the override.
- **XPaths and view anchors.** For every inherited view, confirm each anchor (field name, `name`
  of page/group/button) still exists in the target parent view. A missing anchor fails the
  install; a moved one lands the change in the wrong place.
- **Field and model references** in Python, XML, domains, reports and JavaScript: core renamed
  fields between versions (for example `groups_id` to `group_ids` in 19.0, product
  `detailed_type` to `type` + `is_storable` in 18.0).
- **Grouped reads and display names**: `_read_group` (17.0), `name_get` (removed 18.0).
- **JavaScript**: OWL 2 to OWL 3 (20.0), `publicWidget` to `Interaction` (19.0), QUnit to Hoot
  tests (18.0), legacy widgets. Re-test every screen the addon touches.
- **Reports**: re-render each QWeb report; layouts and the data they receive change.

## 5. Data migration scripts

Write a script whenever stored data must change shape: renamed field or model, changed selection
values, a stored field that replaces a computed one, records to merge or delete.

- Location: `migrations/<target module version>/pre-<name>.py`, `post-<name>.py` or
  `end-<name>.py`, each with `def migrate(cr, version):`. `pre` runs before the addon's models
  are loaded (rename columns here, before the ORM creates empty new ones), `post` after its
  update, `end` after all addons are updated. A folder named `0.0.0` runs on every version change.
- Use SQL in `pre` scripts (the ORM sees the new models only later). In `post` scripts you can
  build an environment: `env = api.Environment(cr, SUPERUSER_ID, {})`.
- Helpers exist and are safer than hand-written SQL: `openupgradelib` (OCA; `rename_fields`,
  `rename_models`, `logged_query`) and Odoo's `upgrade-util` (`util.rename_field`,
  `util.rename_model`, used by Odoo's own upgrade scripts). Use the one the project already uses.
- Make every script idempotent (safe to run twice) and log what it changed.

## 6. Prove it

1. Fresh database of the target version: install every ported addon with tests
   (`-i <addons> --test-enable --stop-after-init`). Tests must pass, and the log must be free of
   new warnings.
2. Upgraded copy of the client database (never production; neutralized): update the custom
   addons (`-u <addons> --stop-after-init`), read the whole log, then open the main screens of
   each addon.
3. Compare before and after on the copy: record counts of the custom models, and the business
   figures they feed (open invoices total, stock valuation, ...).
4. Run `odoo-review` on the diff.

## 7. Report

Per addon: status (ported, blocked, dropped as now standard), what changed, the migration
scripts, tests run, and what still needs functional testing. Blockers first.
