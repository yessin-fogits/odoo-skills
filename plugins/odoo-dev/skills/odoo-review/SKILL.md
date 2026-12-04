---
name: odoo-review
description: >-
  Review Odoo 16.0 to 20.0 addon code against Odoo's official house rules and
  the project's version, dispatching each changed file to the matching
  odoo-guidelines, odoo-web-guidelines, and odoo-security material, then
  judging it on its merits. Use when reviewing a diff, commit, merge request,
  PR, or module ("review this MR", "relis ce module", "code review Odoo"). Not for a full security
  audit of an addon (odoo-security) or for writing new code (odoo-develop).
---

# Reviewing Odoo code

A review has two passes. The house rules, which live in three sibling skills
next to this skill's base directory and are read fresh for every review, are
the floor. The change is then judged on its merits, as its author's most
sceptical colleague would; that pass finds most of the blocking defects.

| Sibling skill | Covers |
| --- | --- |
| `../odoo-guidelines/SKILL.md` | every file outside `static/`; its table maps file types to sections in `guidelines/` |
| `../odoo-web-guidelines/SKILL.md` | every file under `static/`: JavaScript, Owl templates, SCSS, hoot tests |
| `../odoo-security/SKILL.md` | controllers, `ir.access` rows, `sudo()`, raw SQL, `eval`, public or RPC-callable methods |

## Process

1. **Scope.** Work in a local checkout of the revision under review: a
   working tree, a local branch tip, or a remote branch or PR head checked
   out at its current commit. Pin that commit and the base it is compared
   against, and take the diff between the two from the checkout, never from
   a saved copy; branches move and PRs get force-pushed. Every file the
   review reads, in the diff or around it, framework included, comes from
   that checkout; a checkout at another revision, however close, is not a
   source. How to obtain the checkout depends on the machine; do it before
   reading anything. Read each touched module's `__manifest__.py` for its
   purpose and `depends`, the commit messages, and the PR/MR description,
   linked task and comments when there are some. Resolve the Odoo version
   with the `odoo-version` skill, and note whether the addon already runs in
   a production database (then [Stable vs master](#stable-vs-master) applies).
   Find the other half of the change: the same branch in another repository
   of the project (a second custom repo, an OCA fork); the halves are one
   change, so check them out alongside. Locate the Odoo source of the
   project's version (and Enterprise, OCA dependencies) if it is on disk; if
   it is not, the odoo-semantic MCP server can answer for core code when it
   is connected, otherwise say which checks could not be made.
2. **Map.** List every changed file with the guideline sections that apply to
   it, taken from the sibling tables. Every file maps to at least one section:
   Python always gets Imports and Naming, anything under `static/` gets the web
   guidelines, a `tests/` file gets Tests, and an addon already in production
   adds Changes in a stable version to every file. A file left without a
   section is a mapping mistake to fix, never a file without rules. Run the
   version checker on every touched addon:
   `python3 "${CLAUDE_SKILL_DIR}/../odoo-version/scripts/odoo_version_check.py" check <addon> --version <x>`;
   each `ERROR` it prints is a finding.
3. **Read.** Open every mapped section before writing the first finding. The
   files sit in the sibling `guidelines/` folders and are short; `cat` them
   whole.
4. **Rules pass.** Judge the diff against the sections read, then against
   what the diff never shows (below).
5. **Merits pass.** The rules are the floor, not the ceiling. For every changed
   hunk, hunt for the input or state that makes it wrong: edge values,
   rounding, timezones, empty and multi-record calls, concurrency, the second
   run. Check that the commit message's claim is what the code does, that the
   tests would fail without the change, and what the change costs at scale.
   Give this pass the same legwork as the rules pass.
6. **Report.** Each finding carries file and line, the defect, the concrete
   failure scenario, a fix, and the guideline section it applies, or
   *judgement* when it came from the merits pass. A finding that rests on
   code outside the diff names the revision it was read at. Close with a
   **Guidelines read:** line listing every section opened. Flag; fix only
   what is unambiguous.

The review is complete when every changed file is mapped, every mapped section
has been read, every hunk has had both passes, and every finding names its
section or its failure scenario.

## Stable vs master

For an addon already running in production (or a fix to an Odoo or OCA stable
branch), the existing file style supersedes the guidelines: keep the diff
minimal, match the surrounding code, and check the change against
[Changes in a stable version](../odoo-guidelines/guidelines/stable.md#changes-in-a-stable-version).
For a new addon, apply the guidelines to new code, and to existing code only
when a file is under major change (do a separate *move* commit first).

## Version traps

Odoo's ORM and view/template syntax change between major versions (`attrs=`
gone in 17.0, `<tree>` and `name_get` in 18.0, `_sql_constraints` ignored in
19.0, `ir.model.access` replaced in 20.0). Before flagging or writing an API or
attribute, confirm it exists in the project's version: the `odoo-version`
matrix first, then the Odoo source of that version (`git grep` the ORM source
or a usage), rather than trusting a remembered API. Flag code that targets a
version other than the project's as a defect even when it happens to run.

Derived from the `skills/` directory of Odoo 20.0 (Copyright Odoo S.A.,
LGPL-3), modified for integrator projects on Odoo 16.0 to 20.0.

## Code the diff never shows

Odoo modules extend each other, including modules outside this repository
(enterprise, customer addons). Anything the diff changes may be consumed by
code it never shows: methods are overridden, fields and XML ids referenced,
templates called and inherited, data dictionaries and context keys produced
and read on both the Python and JavaScript sides. For each changed method,
field, template, key, or export, find its consumers across every addons path
available and confirm they still hold.

- Overrides: `git grep "def <name>("` and read them. Do they still call
  `super()` with valid arguments, and does the new behaviour hold with their
  additions?
- Renamed or removed names: grep for them in Python, XML, and JavaScript. A
  stale reference in a view, a domain, an xpath, a `patch()`, or an import
  fails only at runtime, or only when that module is installed.
- Shared contracts: a template, a data dictionary, or a context key read in
  one place is produced in others. A new key or a changed requirement must be
  met by every producer, including the JavaScript twin of a Python one, or
  the callers the diff never touched break at render.
- The other half: for a change spread over several repositories, review
  all halves together, and check that the deployment order is stated.
- Studio: a client database may hold Studio fields and views (`x_studio_*`,
  views named `Odoo Studio: ...`) that inherit the views you change. Say when
  a view change can break them.
- In an addon already in production, treat a signature change as a bug on its
  own (see
  [Changes in a stable version](../odoo-guidelines/guidelines/stable.md#changes-in-a-stable-version)).
