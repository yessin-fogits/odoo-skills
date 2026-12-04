---
name: odoo-go-live
description: >-
  Plans and checks the cutover and go-live of an Odoo 16.0 to 20.0 project: go/no-go criteria,
  hour-by-hour cutover plan timed from rehearsals, technical checklist (server, mail, crons,
  backups, integrations, neutralized copies), functional checklist (users, sequences, opening
  balances, lock dates, documents), rollback criteria and hypercare. Use for "go-live
  checklist", "cutover plan", "mise en production", "bascule", "démarrage", "go/no-go". Not for
  writing test scenarios and UAT (odoo-test-plan).
---

# Odoo go-live

Go-lives fail on forgotten details, not on big design problems: a staging copy that emails real
customers, an invoice sequence that restarts at 1, crons still disabled on production, a user
who cannot log in on day one. The plan below makes every such detail a checked line with an
owner.

## 0. Context

Read `ODOO_PROJECT.md` (version, edition, hosting, companies, deliverable language). Ask for the
go-live date, the legacy systems being replaced, the data migration rehearsal timings
(`odoo-functional:odoo-data-migration`), and the UAT status (`odoo-test-plan`).

## 1. Go / no-go

Decided in a meeting a few days before, on criteria fixed in advance: UAT exit criteria met, last
migration rehearsal validated and timed, users trained, production environment ready and tested,
support organised, rollback plan agreed. Each criterion has an owner and a yes/no. A "no" on any
blocking criterion moves the date.

## 2. Cutover plan

A timeline from freeze to opening, built from the rehearsal timings: freeze of data entry in the
legacy system, final extractions, loads in the order of the migration plan, validation of counts
and balances, functional checks, opening to users. Each line: time, task, owner, duration
measured in rehearsal, check that proves it is done. Add buffer; name who decides to roll back
and until when that is possible.

## 3. Checklists

Use [references/checklists.md](references/checklists.md). Every line gets an owner and a status;
lines that do not apply are marked not applicable, not deleted.

## 4. Rollback

Written before the cutover: the conditions that trigger it (for example: balances do not
reconcile by a given hour), the decision maker, and the steps (legacy system reopened, Odoo
closed to users, communication). The legacy system stays readable for an agreed period.

## 5. Hypercare

The first two to four weeks: a daily short meeting, a single channel for users to report
problems, triage with `odoo-support-triage`, a list of known issues shared with users, and
close monitoring of the first month-end closing.

## Deliverable

The go/no-go checklist with decisions, the cutover plan, the technical and functional checklists
with owners and status, the rollback plan, and the hypercare organisation.
