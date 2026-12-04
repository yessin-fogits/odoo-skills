---
name: odoo-data-migration
description: >-
  Plans and runs the migration of legacy data into Odoo 16.0 to 20.0: scope and history depth,
  load order, import templates taken from the target version, external IDs so reloads never
  duplicate, cleaning and mapping rules, opening balances (stock, receivables and payables,
  general ledger) that reconcile, rehearsals and validation with the client. Use for "migrate
  the data", "import customers/products", "opening balances", "reprise de données", "migration
  des données", "import Excel", "soldes d'ouverture". Not for a version upgrade of an existing
  Odoo database (odoo-upgrade) or porting addon code (odoo-port-module).
---

# Odoo data migration

Data migration is where go-lives slip. The causes are always the same: loads done in the wrong
order, files without external IDs (so every reload duplicates), opening balances that count the
same receivable twice, and no rehearsal before the real cutover.

## 0. Context

Read `ODOO_PROJECT.md` (version, edition, hosting, companies, deliverable language); ask for what
is missing. Also: the legacy systems and how data can be extracted, the go-live date, and who on
the client side owns each object's data quality.

## 1. Scope

Per object: source system, volume, history depth (open items only, current year, N years),
owner on the client side, and the decision for closed history (migrate, archive outside Odoo,
or keep the old system read-only). Less history means a faster, safer go-live; push back on
"everything since 2009" unless a legal or business need is stated.

## 2. Load order and templates

- Follow the dependency order in [references/load-order.md](references/load-order.md): a record
  is loaded after every record it points to.
- **Build templates from the target database itself**: in the list view of the object, select a
  record, Export, tick "I want to update data (import-compatible export)", choose the fields.
  The column names are then exactly those of the version, including relations.
- Every file has an `id` column with a stable external ID built from the legacy key
  (`legacy_partner_C00412`). Relations use the `field/id` column with the target's external ID
  (`parent_id/id`, `categ_id/id`). Reloading the file then updates instead of duplicating.
- One2many lines (order lines, BoM lines, pricelist items) go in the same file, one row per line,
  with the parent columns left empty on the continuation rows.
- Mapping tables for every code that differs: units of measure, taxes, accounts, payment terms,
  countries and states, product categories, salespeople. Kept in the project, validated by the
  client.

## 3. Cleaning rules

Write them per object, agreed with the data owner: duplicates (partners by VAT, email, name),
mandatory fields, formats (phone, VAT, IBAN), inactive records (archive or skip), free-text
values to map. Produce an exceptions file per load: rows rejected and why, for the client to fix
at the source.

## 4. Loading

- Up to a few thousand rows: the import screen, always with **Test** first, on a copy.
- Larger volumes or repeated rehearsals: a script calling the model's `load(fields, rows)`
  method through the external API (the same import engine, with external IDs), in batches of
  a few hundred to a few thousand rows, logging every error.
- Never write imported data with SQL: it bypasses computed fields, constraints and accounting
  rules.
- Back up the database before each load step; load on a copy first, always.

## 5. Opening balances

| Balance | Recommended way | Trap |
|---|---|---|
| Stock | Inventory adjustment per location (and lot/serial), with the cost per product set first so the valuation matches | Quantities loaded before costs post a zero valuation |
| Customer and supplier open items | One open invoice or bill per legacy open item, with due date and residual amount, against an opening/suspense account | Also loading these accounts in the trial balance counts them twice |
| General ledger | One opening journal entry with the trial balance at cutover date, excluding the receivable/payable (and stock) accounts already covered above, balanced on the opening account | The opening account must end at zero |
| Bank | Opening balance per bank journal, matching the bank statement at cutover | Unreconciled legacy items left in the balance |
| Fixed assets (Enterprise) | Assets with original value, start date and accumulated depreciation | Depreciation posted twice for the cutover month |

The accountant validates the method before the first rehearsal.

## 6. Rehearse and validate

- At least two full rehearsals on copies, each timed step by step: the timings become the
  cutover plan (`odoo-delivery:odoo-go-live`).
- Validation report per object: legacy count versus Odoo count, sums (open receivables total =
  legacy aged balance, stock value = legacy valuation, trial balance = legacy trial balance),
  and a sample checked by key users. The client signs it.

## Deliverable

The migration plan (scope table, load order, owners, rehearsal dates), the templates and mapping
tables, cleaning rules, load scripts if any, and the validation report per rehearsal.
