---
name: odoo-fit-gap
description: >-
  Fit-gap (gap analysis) of client requirements against Odoo 16.0 to 20.0: each requirement typed
  Standard, Configuration, Studio, OCA module, Third-party addon, Custom development, Process change or Out of scope,
  with evidence from the client's version and edition, hosting constraints (Odoo Online accepts no
  custom code), the company's Studio and OCA policy, cross-requirement impacts and an estimate
  basis. Use for "fit-gap", "gap analysis", "is this standard", "what needs development",
  "analyse d'écart", "estimation", "chiffrage", "standard ou spécifique". Not for a Tunisian
  invoicing and El Fatoora assessment (odoo-tn-accounting-fit-gap) or for writing the design of
  one gap (odoo-functional-spec).
---

# Odoo fit-gap

The fit-gap is a commitment: the client reads in it what Odoo already does and what will be
built. Two errors cost an integrator its credibility: a feature announced as standard that is
not in the client's version or edition, and an estimate nobody can defend. Every verdict here
carries evidence, and what was not verified says so.

## 0. Project context

Read `ODOO_PROJECT.md` at the project root. The fit-gap needs all of: Odoo version, edition
(Community or Enterprise), hosting (Odoo Online, Odoo.sh, on-premise), localizations, whether
Studio is allowed, whether OCA and third-party vendor modules are allowed, deliverable language. Ask for whatever is
missing, in one message, and offer to save it. Never default to the latest version.

Input: a requirements set (ideally from `odoo-requirements`, with IDs and acceptance criteria).
If the input is raw notes, structure them first with that skill.

## 1. Categories

| Category | Meaning | Allowed when |
|---|---|---|
| Standard | Works after installing the app, with default settings | always |
| Configuration | Settings, master data, rules, automation rules, reports built in the UI; no code, no Studio | always |
| Studio | Done with Odoo Studio (fields, views, automations stored in the database) | Enterprise, and the company's policy allows Studio |
| OCA module | A published OCA module covers it for **this version** | Odoo.sh or on-premise, and the policy allows OCA |
| Third-party addon | An addon supported by an identified vendor | Confirm hosting supports installation, the vendor supports this series and edition, and the client accepts the dependency |
| Custom development | A custom addon | Odoo.sh or on-premise |
| Process change | The client adapts the process to the standard | always; needs client agreement |
| Out of scope / not feasible | Not delivered, with the reason | always |

Hosting rule: on **Odoo Online**, custom development and OCA modules are impossible. A need that
requires them is either moved to Studio/configuration/process change, or the hosting must change:
say so explicitly in the row and in the summary.

A requirement can split into several rows when parts fall into different categories (the
approval flow is configuration, the special PDF is development).

## 2. Evidence for each verdict

| Verdict | Evidence required | Without it |
|---|---|---|
| Standard / Configuration | Checked in a test database of the same version and edition (menu path and steps), or the Odoo documentation page of that exact version | Mark `To verify` and count it as a risk |
| Studio | What Studio will create (fields, views, automation) and that it is Enterprise | |
| OCA module | Repository, branch = project version, module name, `development_status` from its manifest, what it does not cover | Not an OCA verdict |
| Third-party addon | Exact vendor, addon and release, compatible hosting, license and recurring cost, maintenance owner, upgrade terms, and sandbox evidence for the critical flow | Mark `To verify`, assign an owner and record uncovered steps |
| Custom development | One-paragraph functional design (what, where in the flow, rules) and complexity drivers | |
| Process change | What the client gives up and who agreed | Mark `To validate with client` |

Check edition availability: many apps are Enterprise-only (see
[references/editions.md](references/editions.md)). A feature that exists only from a later
version is not standard for this project; note it as an argument for the version choice instead.

Verification sources in order: a test database of the version (the user signs in themselves;
never handle passwords, never use a production database), the documentation at
`https://www.odoo.com/documentation/<version>/applications/`, the Odoo source of that version or
the odoo-semantic MCP server when connected (`check_module_exists`, `describe_module`), the OCA
repository on GitHub for that branch.

## 3. Traps to check on every row

- Enterprise-only app or feature proposed to a Community client.
- Feature of a later version, or removed in this one.
- Feature that needs a localization module (e-invoicing, fiscal reports, payroll) not available
  for the country.
- "Standard" that works only with a different process than the client described: then it is
  Standard + Process change, say which part changes.
- Configuration that conflicts with another requirement (one costing method per product
  category, one invoicing policy per product, multi-step routes for all products of a
  warehouse).
- Studio on a flow that will need code later: Studio and code on the same object age badly;
  flag it.
- Volume: standard screens and reports with the client's volumes (thousands of lines per order,
  millions of moves) may need performance work.

## 4. Cross-requirement impacts

List the decisions that touch many rows: multi-company, multi-currency, lots/serials, multi-step
warehouse routes, analytic accounting, approval levels, languages. For each, the rows it affects
and the order in which they must be settled.

## 5. Estimate basis

Do not invent day rates. Size each Configuration, Studio, OCA, Third-party addon and Development row:

- Complexity S / M / L / XL with the drivers that justify it (new model, number of screens,
  reports, integrations, data volume, uncertainty).
- If `ODOO_PROJECT.md` or the user provides the company's grid (for example S = 1-2 days), apply
  it and show the formula; otherwise leave sizes only.
- Separate lines for what is not per requirement: data migration, training, project management,
  tests and go-live support, so the total is complete. Show vendor fees separately from implementation effort.
- Assumptions and exclusions as a list: an estimate without them cannot be defended.

## 6. Deliverable

A matrix with columns: ID, requirement (short), flow, category, solution (what exactly: app,
setting, module, design summary), evidence (link, menu path or OCA reference), verified (yes /
to verify), complexity and drivers, risks, open questions. Plus: a summary per category and per
flow, the cross-requirement decisions, blockers (hosting, edition, missing localization), the
assumptions and exclusions. Produce `.xlsx` too if requested and a spreadsheet skill is
available.

## Quality gate

- No `Standard` or `Configuration` row without evidence or a `To verify` flag.
- No `Studio` row for a Community client or against the company's policy; no `OCA`/`Development`
  row on Odoo Online. Apply the same hosting restriction to vendor addons requiring server code.
- Every development row has a functional design paragraph good enough to start
  `odoo-functional-spec`.
- The totals add up and every size has its drivers.
