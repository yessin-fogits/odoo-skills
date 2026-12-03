# Access rights

Two data models exist, depending on the version. Use the one of the project's version.

**16.0-19.0: `ir.model.access` + `ir.rule`.**

- `security/ir.model.access.csv` with columns
  `id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink`: one row per
  model and group. A model without any row is inaccessible (and logs a warning at load).
- Record rules are `ir.rule` records in `security/<module>_security.xml`:
  `model_id`, `domain_force`, `groups`, `perm_*`. Rules **with** groups are OR-ed together for
  the user's groups; **global** rules (no group) are AND-ed onto every user and can never be
  widened by a group rule.
- Multi-company models get a global rule:
  `[('company_id', 'in', company_ids)]` (`company_ids` is the user's allowed companies; use
  `['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]` when the company is
  optional).

**20.0: one `ir.access` model.** The old ACLs and record rules are unified into `ir.access`,
declared in `security/ir.access.csv` with columns `id,name,model_id,group_id/id,operation,domain`.
`odoo-bin upgrade_code --script 19.4-00-ir-access` converts a 19.0 module.

- `operation` is required: a subset of `crud` letters (`r`, `cru`, `crud`, ...);
  a row applies to exactly the operations it lists. The optional `domain`
  restricts the row to matching records (what record rules used to do).
- Rows **with** a group are *permissions*: OR-ed together (union over the
  user's groups); a row's domain limits only what that row grants. Rows
  **without** a group are *restrictions*: AND-ed onto **every** user; they
  never grant anything, and non-overlapping restrictions can lock everyone
  out.
- Default deny: a model with no permission row is inaccessible. Granting to
  everyone (portal/public included) is done via `base.group_everyone`.
- Multi-company models need a group-less restriction row with a company
  domain: `"[('company_id', 'in', company_ids)]"` (append `+ [False]` when the
  company is optional).

**All versions.**

- Flag any create/write/delete granted to `base.group_portal`, `base.group_public` (or, on
  20.0, `base.group_everyone`); scrutinize even read on models holding personal or
  business-sensitive data.
- Give each new model rows for the groups that use it, not `base.group_user` by reflex:
  a wizard (`TransientModel`) needs rows too, from 14.0 on.

For auditing beyond the data files (`sudo()`, SQL, public methods, ...), use the
`odoo-security` skill.
