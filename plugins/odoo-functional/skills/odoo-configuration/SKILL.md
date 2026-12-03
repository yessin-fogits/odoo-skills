---
name: odoo-configuration
description: >-
  Turns the Standard and Configuration part of an Odoo 16.0 to 20.0 fit-gap into an executable
  configuration workbook: tasks ordered by prerequisite, exact menu paths and values checked in a
  database of the client's version, irreversible settings flagged for client sign-off before they
  are set, and a test proving each task. Use for "configuration plan", "set up the database",
  "what do we configure first", "paramétrage", "plan de configuration", "run-sheet", "checklist
  de paramétrage".
---

# Odoo configuration workbook

A fit-gap says *what* is configuration; the consultant still needs *where to click, in which
order, with which values*, and the proof that it works. The expensive mistakes are settings done
in the wrong order and settings that cannot be changed once documents exist.

## 0. Context

Read `ODOO_PROJECT.md` (version, edition, hosting, localizations, deliverable language) and ask
for what is missing. Also ask:
- which test database to verify against (URL; the user signs in themselves; confirm it is not
  production);
- the language of the users' interface, so menu paths are written as they will see them.

Input: fit-gap rows typed Standard, Configuration or Studio, with their requirement IDs. If there
is no fit-gap yet, run `odoo-fit-gap` first.

## 1. Decide the irreversible settings first

List every setting from [references/setup-order.md](references/setup-order.md) section
"Decide before anything else" that the project touches, with the option recommended for this
client and the consequence of each alternative. These need an explicit client decision recorded
in the workbook before the task that sets them. Do not set them on a guess.

## 2. Order the tasks

Build the task list from the fit-gap rows, then order it by prerequisite using the setup order
(company and localization, then accounting basics, then products and warehouses, then the
flows). A task depends on the records it uses: a pricelist needs the currencies, a route needs
the warehouse steps, a tax mapping needs the taxes.

## 3. Write each task

| Field | Content |
|---|---|
| Task ID | `CFG-<NNN>` in execution order |
| Requirement IDs | From the fit-gap |
| App / module to install | When the task needs a module that is not installed |
| Where | Menu path in the user's interface language, checked in the version's database |
| What | Exact values to enter, or the master data file to import |
| Why | One line linking to the requirement |
| Depends on | Task IDs |
| Test | Steps and expected result that prove it works (create an order, post an invoice, ...) |
| Status, owner, date | Filled while executing |

Menu paths move between versions and depend on installed apps and debug mode. Read them in the
database (or the documentation of the version). A path you could not verify is marked
`to confirm`, and the workbook header says it is unverified: an invented path gets executed.

## 4. Master data versus settings

Separate settings (done once, by hand or recorded) from master data (customers, products,
accounts, prices), which belongs to `odoo-data-migration` with import templates. A task that
says "create the 400 products" is a data task.

## 5. Replay on the next databases

Configuration is done first on a test database, then again on the production database before
go-live. Say how each task will be replayed: by hand from this workbook, by importing a file, or
by a configuration module in the project repository for settings that must be identical on every
database. Note the tasks that cannot be replayed by import (localization package, company
currency).

## Deliverable

The configuration workbook (document or spreadsheet; an HTML checklist if the team wants to tick
tasks), with: header (version, edition, database used for verification, verified or not), the
irreversible decisions with the client's choices, the ordered tasks, and the list of
requirements not covered by configuration (sent back to the fit-gap).
