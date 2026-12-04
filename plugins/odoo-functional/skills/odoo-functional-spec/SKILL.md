---
name: odoo-functional-spec
description: >-
  Writes the functional specification of an Odoo gap (a custom development, a Studio
  customization or an OCA module adaptation) for Odoo 16.0 to 20.0: the standard behaviour of the
  client's version first, then the new behaviour, business rules, data, screens, documents,
  security, edge cases and acceptance tests, so the client can sign it and a developer can build
  it without guessing. Use for "write the spec", "functional design", "spécification
  fonctionnelle", "spec this gap", "conception fonctionnelle", "ticket description". Not for
  gathering requirements in workshops (odoo-requirements) or classifying them (odoo-fit-gap).
---

# Odoo functional specification

A specification is finished when two people can use it without calling its author: the client
signs it because it describes their business in their words, and the developer builds it because
every rule, value and exception is written down. Most rejected developments come from a rule
that "everybody knew" and nobody wrote.

## 0. Context

Read `ODOO_PROJECT.md` (version, edition, hosting, Studio and OCA policy, deliverable language);
ask for what is missing. Input: the requirement(s) and fit-gap row(s) the gap comes from, and any
client material. Write in the deliverable language; Odoo technical names stay verbatim.

## 1. Start from the standard of the client's version

Describe what Odoo does today, in this version and edition, on the screens involved: the
object, the menu, the existing fields and buttons, the existing rules. Verify it in a test
database of the version (the user signs in) or the documentation of that version; mark anything
unverified. A spec that describes a standard Odoo of another version sends the developer to
extend things that do not exist.

## 2. Write the specification

Use [references/template.md](references/template.md). Rules for its content:

- **Business rules are numbered** (`BR-1`, `BR-2`, ...) and each one is a statement a tester can
  check: condition, result, exception. Formulas are written with their rounding, currency and
  units. Dates say which timezone and whether they are included.
- **Data**: each new piece of information has a business name, type, mandatory or not, default,
  who fills it, where it is shown, and whether it is computed (and from what). Say what happens
  to existing records when the feature arrives (a default value, a migration, nothing).
- **Security**: which roles see, create, change, delete; multi-company behaviour.
- **Every exception path**: refusal messages (exact wording), what happens on cancel, on
  duplicate, on return or credit note, on archived or deleted related records.
- **Acceptance tests** in Given / When / Then, at least one per business rule plus the refusal
  cases. These become the UAT scripts (`odoo-delivery:odoo-test-plan`).
- **No code design.** Name the Odoo objects involved (`sale.order`, `stock.picking`) so the
  developer starts in the right place, but leave fields, methods and modules to the developer.
  An optional "technical hints" box may list constraints the developer must know (an
  integration contract, a performance volume).
- **Impacts**: other flows, reports and integrations that read the same data; behaviour after a
  version upgrade if the spec relies on something that changes between versions.

## 3. Quality gate

- Every requirement ID it covers appears, and every acceptance criterion of those requirements
  is covered by a test.
- No "etc.", "and so on", "manage", "handle", "as usual" without the actual content.
- Every value the developer needs is present (lists of states, thresholds, accounts, email
  recipients) or is an open question with an owner.
- A non-technical reader can follow the process section without the screens section.

## Deliverable

The specification document, plus the list of open questions to send to the client. Status
`Draft` until the client validates it; record the validation date and name.
