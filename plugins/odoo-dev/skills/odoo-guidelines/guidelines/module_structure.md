# Module structure and file naming

- Standard directories: `models/`, `views/`, `controllers/`, `data/`,
  `security/`, `static/`, and optional `wizard/`, `report/`, `tests/`,
  `populate/`.
- One model class per file, named after the model with dots as underscores
  (`res_partner.py`), whether the class defines a new model or extends an
  existing one with `_inherit`.
- Suffix conventions: backend views `*_views.xml`, portal/QWeb pages
  `*_templates.xml`, menus optional `*_menus.xml`, data `*_data.xml`, demo
  `*_demo.xml`, wizards `<transient>.py` + `<transient>_views.xml`.
- Security files: access rows in `security/ir.model.access.csv` (16.0-19.0) or
  `security/ir.access.csv` (20.0); groups, record rules (16.0-19.0) and other
  security records in `security/<module>_security.xml`.
- Migration scripts: `migrations/<module version>/pre-*.py`, `post-*.py`,
  `end-*.py`, each defining `migrate(cr, version)`; the folder name is the full
  module version that triggers them (see the `odoo-port-module` skill).
- Controllers: feature-named files, or `<inherited_module>.py` when extending
  another module's controller (e.g. `portal.py`); `main.py` is legacy (still
  widespread in core).
- Reports: a statistics (SQL-view) report is `<model>_report.py` +
  `<model>_report_views.xml`; a printable report splits `<model>_reports.xml`
  (report actions, paperformat) from `<model>_templates.xml` (QWeb templates).
- 20.0: `populate/` holds `populate.blueprint` XML records (`populate_demo.xml`,
  `benchmarks.xml`); an `__init__.py` makes it an importable package for
  custom populate generators. 16.0-19.0 generate data in Python
  (`_populate_factories` on the model, run with `odoo-bin populate`).
- File and directory names are Python identifiers: lowercase, `[a-z0-9_]`.
