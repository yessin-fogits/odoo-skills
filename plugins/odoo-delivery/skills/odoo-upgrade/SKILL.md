---
name: odoo-upgrade
description: >-
  Runs a major version upgrade project of a client database (Odoo 16.0 to 20.0): assessment of
  installed modules and integrations, the upgrade path by edition and hosting (Odoo's upgrade
  service, Odoo.sh, OpenUpgrade for Community), porting of custom addons, repeated test cycles on
  upgraded copies with regression tests and key-figure reconciliation, cutover and hypercare.
  Use for "upgrade from 16 to 18", "plan the migration to 19", "montée de version", "migration
  de version", "upgrade project". Not for porting the code of custom addons alone
  (odoo-port-module) or importing legacy data from another system (odoo-data-migration).
---

# Odoo version upgrade project

The database upgrade itself is done by a tool; what decides success is the preparation around
it: knowing every module installed and what becomes of it, porting the custom code, testing the
upgraded database with real flows several times, and rehearsing the cutover. Plan it as a
project, not as a weekend task.

## 0. Context

Read `ODOO_PROJECT.md` (current version, edition, hosting, companies) and ask for the target
version and the constraints (date, budget, freeze periods such as year-end closing).

## 1. Assessment

- **Modules**: the list of installed modules of the production database (Apps, filter
  "Installed", or the `ir.module.module` records with state `installed`), classified: Odoo core,
  Enterprise, OCA, custom, other vendors. Studio customizations listed separately.
- **For each non-core module**: exists for the target version? OCA: branch and maturity in its
  repository. Vendor modules: the vendor's upgrade. Custom: porting effort
  (`odoo-dev:odoo-port-module`), or dropped because the target does it in standard.
- **What the target changes**: new behaviours of the flows the client uses (check the release
  notes and documentation of each version crossed), deprecated features, and for developers the
  `odoo-version` matrix.
- **Integrations**: every system that calls Odoo or is called by it. When the target is 19.0 or
  later, plan the move of XML-RPC/JSON-RPC clients to the JSON-2 API (the old endpoints are
  deprecated and planned for removal in 22.0).
- **Blockers first**: a module with no target version and no replacement stops the project until
  a decision is taken.

## 2. Upgrade path

| Edition and hosting | Database upgrade |
|---|---|
| Enterprise, Odoo Online | Done by Odoo on the Odoo Online platform; no custom code to port, test the Studio customizations |
| Enterprise, Odoo.sh | Odoo.sh upgrade feature on a staging branch, with the ported custom code in the branch |
| Enterprise, on-premise | Odoo's upgrade service (upgrade.odoo.com): test requests first, then the production request |
| Community | OpenUpgrade (OCA), version by version, with its documented coverage per module |

Follow the upgrade documentation of the target version
(`https://www.odoo.com/documentation/<target>/administration/upgrade.html`) for the exact
procedure; never upgrade the production database directly without test cycles.

## 3. Test cycles

Repeat until a cycle passes, each time on a **fresh copy of production**:

1. Upgraded database (from the path above), with the ported custom addons updated on it.
2. Technical check: the whole update log read, errors and warnings explained, scheduled actions
   and integrations kept disabled (neutralized copy).
3. Functional regression: the regression pack (`odoo-test-plan`) run by the team, then key users
   on their daily flows.
4. Key figures compared between production and the upgraded copy, at the same date: trial
   balance, open receivables and payables, stock valuation and quantities, record counts of main
   objects. Any difference is explained.
5. Issues sorted: upgrade-script problem (report to Odoo with the request reference, or to
   OpenUpgrade), custom code (developers), configuration or training (consultants).
6. Time every step: the last cycle's timings become the cutover plan.

## 4. Cutover and after

Freeze, final production upgrade with the timings of the last cycle, smoke tests on each flow,
go/no-go, and the rollback plan (the pre-upgrade backup and the old version kept ready). Then
hypercare as for a go-live (`odoo-go-live`) and the first month-end closing watched closely.

## Deliverable

The upgrade plan: assessment table (module, type, status in target, action, owner), blockers and
decisions, path and procedure, test cycle schedule and reports, key-figure reconciliation
template, cutover plan.
