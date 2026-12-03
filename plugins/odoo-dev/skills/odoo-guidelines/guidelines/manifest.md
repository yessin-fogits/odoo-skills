# Manifest

- `name` is required. `version` is `<odoo series>.<major>.<minor>.<patch>`
  (`17.0.1.2.0`): the series prefix tells every tool which Odoo the addon
  targets, and the full version names the `migrations/<version>/` folder that
  runs on update. Bump it whenever data or stored fields change.
- `depends` lists every module whose features or resources are used, direct
  dependencies only. Don't list `base`: a manifest without `depends` gets
  `['base']` injected, and upgrading `base` upgrades every installed module
  whether or not it lists it.
- `data` files are always installed/updated; `demo` files load only in demo
  mode. Keep load order correct (a record's dependencies first).
- `license` defaults to `LGPL-3`; set it deliberately and correctly.
- `auto_install` is only for "link" modules (installed automatically when their
  dependencies are); it can also be a *subset* of `depends` that triggers the
  auto-install (an empty list: always installed).
- `application` is `True` only for full apps, not technical modules.
- Declare non-Odoo requirements in `external_dependencies` (`python`/`bin`).
- An Enterprise module in `depends` makes the addon Enterprise-only, and an OCA
  module makes the OCA repository a deployment requirement; say so in the
  addon's description and in the project's README.
- `assets` declares how static files load into bundles (don't register assets
  ad-hoc elsewhere).
