# Frequent Odoo errors and their usual causes

Messages are quoted as Odoo prints them (16.0 to 20.0; small wording differences between
versions). "Usual cause" is where to look first, not a conclusion.

| Message (excerpt) | When | Usual cause | Where to look |
|---|---|---|---|
| `Element '<xpath expr=...>' cannot be located in parent view` | install/update, or opening a view | The anchor no longer exists in the parent view: parent changed (version upgrade, other addon update) or a positional XPath | Parent view arch of the running version; anchor on `name` |
| `Field "x" does not exist in model "y"` | install/update | Field removed or renamed in this version, missing `depends` on the addon defining it, or typo | `depends` of the addon; field in the version's source |
| `External ID not found in the system: module.xml_id` | install/update, `env.ref()` | Missing dependency on `module`, data file load order, record deleted by the user | Manifest `depends` and `data` order |
| `Record does not exist or has been deleted.` (`MissingError`) | runtime | A stored id points to a deleted record; a cached recordset used after unlink | Who deleted it; `ondelete` of the relation |
| `You are not allowed to access '...' records.` / `... modify ...` (`AccessError`) | runtime | Missing access row for the user's group, or a record rule excluding the record (multi-company is the usual one) | Access rights and rules of the model; the user's groups and allowed companies |
| `The operation cannot be completed: ... record rules` | runtime | Record rule domain excludes the record for that operation | `ir.rule` (16.0-19.0) or `ir.access` domain rows (20.0) |
| `ValueError: Invalid field 'x' on model 'y'` | runtime, domains | Field name in a domain, `default_` context key or `create` vals that does not exist in this version | The caller building the domain or the vals |
| `psycopg2.errors.UniqueViolation` / `IntegrityError` | create/write, import | SQL unique constraint; duplicate in imported data | The constraint (`_sql_constraints` or `models.Constraint`) and the data |
| `null value in column "x" violates not-null constraint` | update, create | New `required=True` field on a table with rows and no default | Add a default or a pre-migration script |
| `RecursionError: maximum recursion depth exceeded` | runtime | Compute or onchange that writes a field it depends on; override calling itself instead of `super()` | The compute chain of the field |
| `ValidationError` raised from `_check_...` | create/write | An `@api.constrains` method rejected the data, maybe from another addon | `grep -rn "_check_" ` on the model |
| `could not serialize access due to concurrent update` | runtime, crons | Two transactions writing the same rows; Odoo retries a few times | Crons overlapping with users; long transactions |
| `Odoo Server Error` then `OwlError` / `UncaughtPromiseError` in the console | browser | JavaScript error: a patched component whose parent changed, a missing asset, an OWL 2/3 mismatch | Browser console with `?debug=assets`; the addon's `static/src` |
| `Missing widget` / `Cannot find the definition of component` | browser | Widget or component not registered in this version, or asset bundle not updated | `assets` in the manifest; registry name in the version's source |
| `Failed to load registry` with an `ImportError` above it | server start, update | Python error in an addon, missing Python dependency | First traceback in the log; `external_dependencies` |
| `virtual real time limit (... s) reached` / worker killed | long requests, crons | Request or cron longer than `limit_time_real` / CPU limit | Batch the work; the profiler |
| `Memory limit (...) reached` | exports, reports, crons | Too many records loaded at once, big attachments | Batch, stream, `limit_memory_hard` only after fixing |
| QWeb `Error while render the template` / `AttributeError` in a report | printing | Template reads a field missing in this version or on this record type | The template and `_get_report_values` |
| `wkhtmltopdf` errors, blank PDFs | printing | wkhtmltopdf version (Odoo needs the patched Qt build), `report.url` / `web.base.url` unreachable from the server | Server-side wkhtmltopdf version and URL settings |
