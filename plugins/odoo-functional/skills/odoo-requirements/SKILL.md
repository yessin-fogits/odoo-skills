---
name: odoo-requirements
description: >-
  Business-analyst skill for Odoo projects: prepares discovery workshops per business flow
  (question bank, agenda, documents to request) and turns raw client material (workshop notes,
  emails, cahier des charges, RFP, transcripts) into atomic, testable requirements with
  acceptance criteria, volumes and an open-questions log. Use for "prepare the sales workshop",
  "analyse these notes", "write the requirements", "what should we ask the client", "atelier",
  "expression de besoin", "compte rendu", "cahier des charges", "recueil du besoin". Not for
  typing requirements as standard or development (odoo-fit-gap) or designing one gap
  (odoo-functional-spec).
---

# Odoo requirements

A requirement set is good when a consultant can run the fit-gap on it and a client can sign it
without a meeting to explain it. Raw notes describe today's process and today's tools; the job
is to extract the need behind them, the rules, the volumes, and what is still unknown.

This skill does **not** decide Standard / Configuration / Studio / OCA / Development: that is
`odoo-fit-gap`. It never estimates effort.

## 0. Project context

Read `ODOO_PROJECT.md` at the project root if it exists (version, edition, hosting,
localizations, Studio and OCA policy, deliverable language). Otherwise ask once for what the
task needs: client, sector, countries and companies, Odoo version and edition if already chosen,
apps in scope, project phase (presales, analysis, build), and the deliverable language. Offer to
save the answers in `ODOO_PROJECT.md`. Write deliverables in the deliverable language; keep Odoo
technical names (`sale.order`, module names) verbatim.

## Mode A: prepare a workshop

1. One workshop per **business flow**, not per Odoo app: the client thinks in flows (order to
   cash, procure to pay, plan to produce, record to report, hire to retire, ...), and the gaps
   hide at the borders between apps.
2. Build the pack from [references/question-bank.md](references/question-bank.md): keep the
   questions that apply to this client, add sector-specific ones, and order them along the
   flow.
3. Deliverable: agenda (flow steps with time boxes), attendees needed (decision maker plus the
   people who do the work), documents and samples to request before the workshop (a real
   invoice, delivery note, price list, product list extract, current reports, org chart), and
   the question list with space for answers.

## Mode B: structure raw material into requirements

1. **Read everything** before writing. List the sources with author and date; when two sources
   contradict, keep both and raise a question, never pick one silently.
2. **Extract per flow**: actors, triggers, steps, documents, business rules (conditions,
   calculations, thresholds, approvals), data and volumes, reports and legal obligations,
   integrations, data to migrate.
3. **Write atomic requirements**, one need per line:

| Field | Content |
|---|---|
| ID | `<FLOW>-<NNN>` (e.g. `O2C-012`), stable once shared |
| Flow / step | Where it sits in the flow |
| Actor | Role, not person |
| Need | What must be possible, in business words ("The sales manager approves any quotation with a discount above 15% before it is sent") |
| Business rule | Conditions, formulas, thresholds, exceptions |
| Data and volume | Objects, key fields, volumes and frequency (orders per day, lines per order, products, companies, users) |
| Priority | Must / Should / Could / Won't (this phase) |
| Acceptance criteria | Given / When / Then, at least one per rule, including the refusal case |
| Source | Document and quote or meeting and date |
| Open questions | IDs from the questions log |

4. **Separate need from solution.** "Add a field X on the order" is a solution; ask what it is
   for and write that need, unless the client imposes the solution (then say so).
5. **Volumes and non-functional needs** are requirements too: they decide designs (batch
   processing, performance, hosting). So are legal and localization needs (e-invoicing,
   fiscal reports, payroll country), and every integration and data migration.
6. **Questions log**: question, why it matters (which decision it blocks), who must answer,
   by when. A gap you cannot fill is a question, never an assumption written as fact. If you
   must assume to go on, write `ASSUMPTION:` and list it in the log too.

## Quality gate (before handing over)

- Every flow is covered end to end, including its last step (order to cash ends at the payment
  reconciled, procure to pay at the vendor bill paid, stock flows at the valuation in accounting).
- Every requirement has at least one acceptance criterion a tester can execute.
- No requirement contains "etc.", "as today", "manage", "handle" without saying what that means.
- Contradictions and assumptions are all in the questions log.
- Nothing classifies a requirement as standard or development.

## Deliverable

A requirements document (or workbook) with: context and scope, sources, flows (one short
narrative each), the requirements table, the questions log, and the assumptions. If a
spreadsheet is wanted and a spreadsheet skill is available, also produce it as `.xlsx` with one
sheet per table.
