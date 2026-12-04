---
name: odoo-support-triage
description: >-
  Triages Odoo 16.0 to 20.0 support tickets like an experienced support lead: collects the
  missing facts, reproduces on a copy, classifies (usage, configuration, data, access rights,
  custom bug, Odoo standard bug, infrastructure or integration, change request), sets priority,
  routes to the right person, and drafts the answer to the user. Use for "a user reports...",
  "triage this ticket", "support request", "incident", "ticket client", "le client signale",
  "anomalie", "bug en production". Not for finding the root cause of a traceback or slowness in
  code (odoo-debug).
---

# Odoo support triage

Most tickets are not developer work: they are usage questions, configuration or data. Sending
everything to a developer is slow and expensive, and fixing a standard Odoo bug in custom code
creates debt at the next upgrade. Triage decides what the ticket really is before anyone fixes
anything.

## 1. Collect what is missing

Read `ODOO_PROJECT.md` for version, edition and hosting. From the ticket, gather; ask the user
in one message for what is missing:

- database, user and company concerned; the record's URL or reference;
- exact steps, expected result, actual result, error message or screenshot;
- since when, how often, for one user or all, for one record or all;
- what changed recently (deployment, module update, configuration, import, upgrade);
- business impact: is a flow blocked, is there a legal or customer deadline, is there a
  workaround.

## 2. Reproduce

On a recent neutralized copy, never on production. Then narrow down:

- as the same user, then as an administrator: works for the admin only means access rights;
- in the same company, then another: multi-company rules;
- on a new record versus the reported one: data problem;
- on a database of the same version with only standard modules (and Enterprise if relevant), no
  custom or OCA addons: if it still fails, it is an Odoo standard behaviour or bug.

## 3. Classify

| Class | Signs | Route to |
|---|---|---|
| Usage / training | Works when done the documented way | Consultant: answer with the steps |
| Configuration | Behaviour follows a setting that is wrong for the client | Consultant: change on a copy, test, then production |
| Data | One record or a few are wrong; new ones are fine | Consultant; a mass correction is a reviewed script with a backup |
| Access rights | Works for an administrator, fails for the user | Consultant or developer: group or rule change |
| Custom code bug | Fails only with a custom or OCA addon installed | Developer, with `odoo-dev:odoo-debug` |
| Odoo standard bug | Fails on a standard-only database of the version | Odoo support (Enterprise subscription) or upstream issue; temporary workaround marked as such |
| Infrastructure / integration | Timeouts, server errors for everyone, external system failures | Operations / developer |
| Change request | The system does what was specified; the user wants something else | Account manager: new requirement (`odoo-functional:odoo-requirements`), not a bug |

## 4. Priority

| Priority | Definition | Target |
|---|---|---|
| P1 | Production down, or a legal or financial deadline at risk, no workaround | Immediate, continuous |
| P2 | A main flow blocked for several users, no workaround | Same day |
| P3 | A flow impaired, workaround exists | Planned |
| P4 | Question, cosmetic, improvement | Backlog |

Use the client's contractual service levels when they exist instead of the targets above.

## 5. Answer and record

- **To the user**, in their language and in business words: what happened, what to do now
  (workaround), what happens next and when. No stack traces, no field names.
- **Internal note**: class, priority, reproduction steps on the copy, evidence (log lines,
  screenshots), suspected component, and who it is assigned to.
- **Fixes on production**: configuration changes after testing on a copy; data corrections only
  by a reviewed procedure with a backup first; code only through the normal release process.
- When the same cause shows up again, add it to the team's known-issues list with its answer.
