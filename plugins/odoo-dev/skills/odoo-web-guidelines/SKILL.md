---
name: odoo-web-guidelines
description: >-
  Odoo's official house rules for the web framework code of Odoo addons, made
  valid for Odoo 16.0 to 20.0: the JavaScript, Owl templates and SCSS in
  static/src/ and static/tests/ of any addon (community, enterprise, OCA or
  custom). Use when writing, reviewing, or moving files under static/ in an
  Odoo addon.
---

# Odoo web guidelines

These rules apply to the web framework code an addon ships in `static/src/` and
`static/tests/`: JavaScript, Owl templates (XML) and SCSS. They do not apply to
`static/lib/`, which holds vendored or library-style code, nor to the images and
`static/description/` an addon ships alongside. They are house rules, not general web
development advice.

Guidelines are grouped by domain, one file per domain in `guidelines/`, one section per
guideline. No rule outranks another. Read the sections that match the code you are
touching instead of loading whole files.

| Guideline | Read it when |
| --- | --- |
| [Organize files by feature](guidelines/javascript.md#organize-files-by-feature-not-by-type) | creating a file, or deciding where new code lives |
| [Avoid getters](guidelines/javascript.md#avoid-getters) | adding a computed value to a class or a component |
| [Avoid patching JavaScript code](guidelines/javascript.md#avoid-patching-javascript-code) | extending or overriding behaviour that already exists |
| [SCSS and CSS](guidelines/scss.md#scss-and-css) | touching `*.scss` |
| [Assets](guidelines/assets.md#assets) | adding an image, font, or library |

To add a guideline, follow [AUTHORING.md](AUTHORING.md).

## Versions

The web framework changes more than the server between versions. Resolve the version with
the `odoo-version` skill, then write for that version only:

| | 16.0 | 17.0 | 18.0 | 19.0 | 20.0 |
|---|---|---|---|---|---|
| OWL | 2 | 2 | 2 | 2 | 3: `signal`, `computed`, `proxy`, `effect` |
| `/** @odoo-module **/` on files that import/export | required | required | not needed | not needed | not needed |
| Website and portal code | `publicWidget` | `publicWidget` | `publicWidget` | `Interaction` | `Interaction` |
| Unit tests | QUnit | QUnit | Hoot (QUnit legacy) | Hoot (QUnit legacy) | Hoot |

Never copy OWL 3 code into a 16.0-19.0 addon, or OWL 2 patterns into new 20.0 code without
checking them; `odoo-bin upgrade_code --script owl3-migration` (from the 20.0 source) does the
mechanical part of a port. `patch()` of core components is normal in integrator code (the rule
below targets Odoo's own code): patch the smallest method and call `super`.

Derived from the `skills/` directory of Odoo 20.0 (Copyright Odoo S.A., LGPL-3), modified to
state the Odoo versions each rule applies to.
