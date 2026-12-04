---
name: odoo-version
description: >-
  Resolves the Odoo version (16.0 to 20.0), edition and hosting of the project, then gives the
  exact API of that version and finds code written for another one. Use it before writing,
  reviewing, porting or debugging any Odoo addon code, whenever the version is not yet
  established in the conversation, or when asked "which version is this", "is this valid in 17",
  "check this module against 18.0", "what changed between 16 and 19", "quelle version d'Odoo",
  "ce code marche-t-il en 18". Other odoo-dev skills call it first.
---

# Odoo version

Odoo changes its developer API every year, and most Odoo code an AI has seen belongs to another
version than the project's. Writing `<tree>` for 18.0, `attrs=` for 17.0, `_sql_constraints` for
19.0 or `ir.model.access.csv` for 20.0 produces code that installs badly or silently does nothing.
This skill pins the version first and checks the code against it.

## 1. Resolve the project context

Read `ODOO_PROJECT.md` at the project root if it exists. Otherwise:

1. Run the detector on the repository (standard library only):
   `python3 "${CLAUDE_SKILL_DIR}/scripts/odoo_version_check.py" detect <repo-root>`
   It reads the series prefix of every `__manifest__.py` version (`17.0.1.0.0` means 17.0), an
   `odoo/release.py`, and a `FROM odoo:<x>` Dockerfile line.
2. If the user named a version, it wins over detection; if sources disagree, ask which is right.
3. If nothing is found, ask. Never default to the latest version.
4. Ask edition (Community or Enterprise) and hosting (Odoo Online, Odoo.sh, on-premise) only
   when the task depends on them: Enterprise modules in `depends`, deployment, or anything that
   would need custom code on Odoo Online, where custom Python modules cannot be installed.
5. Offer to save the answers in `ODOO_PROJECT.md` so no other skill asks again:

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

Supported range is 16.0 to 20.0. For 15.0 and older, say the skills do not cover it. For a version
above 20.0, use 20.0 and say every API must be verified. An Odoo Online database can run an
intermediate version (for example 18.2): use the major below for code, and remember that its
screens are closer to the next major.

## 2. Use the API of that version

Read [references/version-matrix.md](references/version-matrix.md) for the rows that match the
task. It covers runtime, ORM, views, security data, controllers, external API, JavaScript and
tests, from 16.0 to 20.0, with the `odoo-bin upgrade_code` scripts Odoo ships.

When the matrix does not cover a symbol, check it, in this order:
1. the odoo-semantic MCP server if it is connected (`lookup_core_api`, `api_version_diff`,
   `model_inspect` with an explicit `odoo_version`);
2. the Odoo source of the project's version if it is on disk (`grep -rn "def <name>" odoo/`,
   `addons/<module>/models/`);
3. the Odoo documentation of that version (`https://www.odoo.com/documentation/<version>/`).
Say which one you used. If none was available, mark the API as unverified in your answer.

## 3. Check code against the version

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/odoo_version_check.py" check <path-to-addons> --version 18.0
```

- Without `--version` each addon is checked against the series of its own manifest.
- `ERROR` lines are constructs that do not exist or no longer work in the target version: fix
  them. `WARNING` lines are deprecated forms or names that may be a field of your own model:
  judge each one.
- `--json` gives machine-readable output; exit code 1 means at least one error.
- For CI, add `--strict`. An unresolved manifest series gives exit 2 when there are no
  compatibility errors. Errors take precedence (exit 1). Supply the project's verified
  `--version` to check addons with unversioned manifests. With `--strict --json`, counts go
  to stderr and stdout keeps the per-addon JSON array.
- Migration scripts (`migrations/`, `upgrades/`) and vendored `static/lib/` are skipped on purpose.

Run it after writing or porting code, and before declaring an addon done. It catches the
mechanical traps only; behaviour still needs the module's tests (see `odoo-develop`).
