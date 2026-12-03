---
name: odoo-guidelines
description: >-
  Odoo's official house rules for addon code, made valid for Odoo 16.0 to 20.0:
  module structure, manifest, Python/ORM, fields, controllers, XML views and
  data, QWeb reports, access rights and record rules, performance, tests. Use
  when writing or reviewing any file in an Odoo addon outside static/ (for the
  JavaScript, Owl templates and SCSS under static/, see odoo-web-guidelines).
---

# Odoo addon guidelines

House rules for code in Odoo addons: core, Enterprise, OCA or a client's custom
addons. Everything an addon ships under `static/` has its own skill:
`odoo-web-guidelines`.

**Versions.** These rules come from the Odoo 20.0 source. A rule that depends on the
version says which versions it covers ("16.0-18.0:", "19.0+:"); a rule without a version
applies to all of 16.0 to 20.0. Resolve the project's version with the `odoo-version`
skill before applying them, and never apply a "20.0" or "19.0+" form to an older project.

Guidelines are grouped by domain, one file per domain in `guidelines/`, one section per
guideline. No rule outranks another. Read the sections that match the files you are
touching instead of loading whole files.

| Guideline | Read it when |
| --- | --- |
| [Module structure and file naming](guidelines/module_structure.md#module-structure-and-file-naming) | creating or moving files in an addon, or adding a module |
| [Manifest](guidelines/manifest.md#manifest) | touching `__manifest__.py` |
| [Imports](guidelines/python.md#imports) | writing Python anywhere in an addon |
| [Naming and model layout](guidelines/python.md#naming-and-model-layout) | naming a model, field, method or variable; laying out a model class |
| [Translate only static literals](guidelines/python.md#translate-only-static-literals) | user-facing strings in Python |
| [Recordsets, domains and context](guidelines/orm.md#recordsets-domains-and-context) | reading records, building domains, passing context |
| [Computes, onchange and constraints](guidelines/orm.md#computes-onchange-and-constraints) | computes, onchange, constraints, indexes, `create` overrides |
| [Methods and extension points](guidelines/orm.md#methods-and-extension-points) | adding a model method, or one another module will override |
| [Transactions and exceptions](guidelines/orm.md#transactions-and-exceptions) | cursors, commits, savepoints, `try`/`except` |
| [Fields](guidelines/fields.md#fields) | declaring or modifying field definitions |
| [Controllers](guidelines/controllers.md#controllers) | touching `controllers/` or `@route` |
| [Views, actions and data records](guidelines/xml.md#views-actions-and-data-records) | touching `views/`, `data/`, or any XML records |
| [Anchor view inheritance on names, never on position](guidelines/xml.md#anchor-view-inheritance-on-names-never-on-position) | extending or overriding an existing view |
| [QWeb PDF reports](guidelines/reports.md#qweb-pdf-reports) | report templates or `_get_report_values` |
| [Access rights](guidelines/security.md#access-rights) | touching `security/` (`ir.access.csv`, groups) |
| [Batch ORM calls](guidelines/performance.md#batch-orm-calls) | ORM calls (`create`/`search*`/aggregates) inside a loop |
| [Performance conventions](guidelines/performance.md#performance-conventions) | code that loops over records or filters query results |
| [Tests](guidelines/tests.md#tests) | touching `tests/` |
| [Plain ASCII punctuation in comments and messages](guidelines/comments.md#plain-ascii-punctuation-in-comments-and-messages) | writing a comment, a docstring, a user-facing string, or a commit message |
| [Changes in a stable version](guidelines/stable.md#changes-in-a-stable-version) | a fix to an addon already running in production, or a contribution to an Odoo or OCA stable branch |

To add or restructure a guideline, follow [AUTHORING.md](AUTHORING.md).

Derived from the `skills/` directory of Odoo 20.0 (Copyright Odoo S.A., LGPL-3), modified to
state the Odoo versions each rule applies to and to address integrator projects.
