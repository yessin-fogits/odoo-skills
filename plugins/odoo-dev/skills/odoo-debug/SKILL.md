---
name: odoo-debug
description: >-
  Diagnoses Odoo 16.0 to 20.0 problems from evidence: tracebacks, server logs, failed module
  installs and updates, access errors, wrong computed values, JavaScript/OWL errors, slow screens,
  cron and worker timeouts. Reproduces on a copy, finds the responsible addon and the root cause,
  and proposes a fix that does not hide the symptom. Use for "I get this error", "the update
  fails", "this screen is slow", "the cron is killed", "traceback", "erreur Odoo", "ça plante",
  "c'est lent". Not for classifying, prioritising and answering a user's support ticket
  (odoo-support-triage).
---

# Debug Odoo

Most Odoo bugs come from the interaction of several addons (core, Enterprise, OCA, custom,
Studio) on one database. Guessing from the error message alone is how symptoms get patched and
the cause stays. Work from evidence, on a copy.

## 1. Collect before thinking

- Version, edition, hosting (`odoo-version` skill), and the list of installed addons that touch
  the model in the error (core, Enterprise, OCA, custom, Studio).
- The **full** traceback or log excerpt: server side from the log file or Odoo.sh logs, client
  side from the error dialog ("See details") or the browser console. The first line of the
  original exception and the last frames inside an addon are the useful part.
- What the user did, as exact steps, and since when it fails (what changed: deployment, module
  update, configuration, data import, version upgrade).
- Who: does it fail for an administrator too? In another company? On one record or all?

## 2. Reproduce on a copy

Never debug on production. Use a neutralized copy (`odoo-bin neutralize -d <copy>` exists from
16.0: it disables mail servers, crons, payment providers and other outgoing integrations).

Useful switches:
- `--dev=all` (16.0: `reload,qweb,xml`; 20.0 adds `access`, which logs the traceback of access
  errors): reload Python on change, read views and templates from disk.
- `--log-level=debug_sql` or `--log-handler=odoo.sql_db:DEBUG` to see the queries;
  `--log-handler=odoo.addons.<addon>:DEBUG` for one addon.
- `odoo-bin shell -c <conf> -d <copy>` to inspect records and call methods with `env`.
- Debug mode in the browser: `?debug=1` (`?debug=assets` for readable JavaScript).

## 3. Find the responsible code

- Read the traceback from the bottom: the last frame inside an addon of the project is usually
  where to look, but the cause may be in a parent call that passed bad data.
- Walk the override chain: `grep -rn "def <method>(" <addons paths>` lists every addon that
  overrides the method; the MRO order follows the module dependency graph. With the odoo-semantic
  MCP server connected, `find_override_point` and `impact_analysis` do this for core code.
- Bisect when the chain is long: reproduce with the suspect addon uninstalled (on the copy), or
  put a breakpoint (`import pdb; pdb.set_trace()` with `--workers=0`) and step.
- For view errors, find which inherited view fails: the error names the view; list the views
  inheriting the same parent (`ir.ui.view` with `inherit_id`), including Studio views.

[references/errors.md](references/errors.md) maps the frequent messages to their usual causes.

## 4. Performance problems

1. Measure first: the Odoo profiler (debug mode, "Enable profiling", or
   `odoo.tools.profiler.Profiler` in code) shows queries and Python time per call; on the
   database, `pg_stat_statements` and `EXPLAIN (ANALYZE, BUFFERS)` on the slow query.
2. Usual causes, in order: an ORM call inside a loop (one query per record), a stored compute
   with wide `@api.depends` recomputed on every write, a non-stored compute shown in a list,
   a missing index on a searched field, `filtered()` on big recordsets instead of a domain,
   record rules with heavy domains, a cron that processes everything in one transaction.
3. Fix the cause (batch, index, store, narrow the depends), then measure again with the same
   scenario. Report before and after numbers.

Workers and crons: `limit_time_cpu`, `limit_time_real` (default 120 s) and
`limit_memory_soft`/`limit_memory_hard` kill long requests. Raising them hides the problem;
split the work in batches (a cron that processes N records per run, or a queue) instead.

## 5. Fix and report

- Fix in the addon that owns the behaviour (see `odoo-develop`), never by editing core or by a
  data patch alone. A data fix on production is a separate, reviewed script with a backup first.
- If the bug is in Odoo standard (reproducible on a database with only core and Enterprise
  addons, no custom code), say so: the fix is an Odoo support ticket or an upstream patch, and a
  local workaround must be marked temporary.
- Report: symptom, root cause (file and line), fix, how it was verified, and any data already
  damaged that needs correction.
