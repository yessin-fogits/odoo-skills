#!/usr/bin/env python3
"""Detect the Odoo version of a project and find code written for another version.

    odoo_version_check.py detect [PATH]
    odoo_version_check.py check PATH [--version 18.0] [--json] [--strict]

`detect` reads every __manifest__.py under PATH (and odoo/release.py or a Dockerfile
`FROM odoo:<x>` when present) and reports the Odoo series they declare.

`check` scans the addons under PATH for constructs that do not exist, were removed or
are deprecated in the target version (16.0 to 20.0). Without --version it uses the
series detected for each addon from its manifest. Exit code 1 when an error is found.

Standard library only; Python 3.8+. The rules mirror references/version-matrix.md.
"""
import argparse
import ast
import json
import os
import re
import sys
from collections import Counter

SUPPORTED = (16, 17, 18, 19, 20)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".tox"}
# Rules whose name collides with fields of other models: reported as warnings only.
WARN_ONLY = {"group_ids", "recordset_grouped", "check_access_new"}
TEXT_EXT = (".py", ".xml", ".js", ".csv")

# Each rule: id, file kind, regex, since, until, deprecated, severity when out of range, fix.
#   kind: "py", "view_xml" (XML outside static/), "data" (py + view_xml), "js" (static/src|tests)
#   since: first major version where the construct exists
#   until: first major version where it no longer works (removed or silently ignored)
#   deprecated: first major version where it still works but warns
RULES = [
    # Python / ORM
    ("name_get", "py", r"\bdef\s+name_get\s*\(", None, 18, 17,
     "override _compute_display_name (search: _rec_names_search)"),
    ("check_access_rights", "py", r"\.check_access_(?:rights|rule)\s*\(", None, 20, 18,
     "use check_access(op) / has_access(op) / _filtered_access(op)"),
    ("check_access_new", "py", r"\.(?:check_access|has_access|_filtered_access)\s*\(\s*['\"]", 18, None, None,
     "before 18.0 use check_access_rights(op) + check_access_rule(op)"),
    ("group_operator", "py", r"\bgroup_operator\s*=", None, 18, None,
     "use aggregator='sum'"),
    ("aggregator", "py", r"\baggregator\s*=\s*['\"]", 18, None, None,
     "before 18.0 use group_operator='sum'"),
    ("sql_constraints", "py", r"^\s*_sql_constraints\s*=", None, 19, None,
     "ignored since 19.0: declare models.Constraint / models.UniqueIndex "
     "(odoo-bin upgrade_code --script 18.1-00-sql-constraint)"),
    ("models_constraint", "py", r"\bmodels\.(?:Constraint|Index|UniqueIndex)\s*\(", 19, None, None,
     "before 19.0 use _sql_constraints"),
    ("osv_expression", "py", r"\bfrom\s+odoo\.osv(?:\.expression)?\s+import\b|\bexpression\.(?:AND|OR)\s*\(", None, None, 19,
     "use odoo.fields.Domain (Domain(...) & Domain(...))"),
    ("domain_class", "py", r"\bfrom\s+odoo\.(?:fields|orm\.domains)\s+import\s+[^\n]*\bDomain\b|\bfields\.Domain\b", 19, None, None,
     "before 19.0 build list domains and combine with odoo.osv.expression.AND/OR"),
    ("env_translate", "py", r"\benv\._\(", 18, None, None,
     "before 18.0 use `from odoo import _` and _('...')"),
    ("lazy_translate", "py", r"\bLazyTranslate\b", 18, None, None,
     "before 18.0 use _lt from odoo"),
    ("tools_sql", "py", r"\bfrom\s+odoo\.tools(?:\.sql)?\s+import\s+[^\n]*\bSQL\b", 17, None, None,
     "before 17.0 pass query parameters to cr.execute"),
    ("read_group_lazy", "py", r"\b_read_group\s*\([^)]*\blazy\s*=", None, 17, None,
     "since 17.0 _read_group(domain, groupby, aggregates) returns tuples and has no lazy"),
    ("api_readonly", "py", r"@api\.readonly\b", 18, None, None,
     "not available before 18.0"),
    ("recordset_grouped", "py", r"\.grouped\(\s*['\"]", 17, None, None,
     "not available on 16.0: build the dict with a loop"),
    ("route_json", "py", r"type\s*=\s*['\"]json['\"]", None, None, 19,
     "use type='jsonrpc' (odoo-bin upgrade_code --script 18.1-02-route-jsonrpc)"),
    ("route_jsonrpc", "py", r"type\s*=\s*['\"](?:jsonrpc|json2)['\"]", 19, None, None,
     "before 19.0 use type='json'"),
    ("auth_bearer", "py", r"auth\s*=\s*['\"]bearer['\"]", 18, None, None,
     "not available before 18.0"),
    ("bearer_scope", "py", r"\bbearer_scope\s*=", 20, None, None,
     "not available before 20.0"),
    # Data (Python and view/data XML)
    ("groups_id", "data", r"\bgroups_id\b", None, 19, None,
     "renamed group_ids in 19.0 on res.users, ir.ui.menu, ir.ui.view, ir.actions.* "
     "(ignore if it is a field of your own model)"),
    ("group_ids", "data", r"\bgroup_ids\b", 19, None, None,
     "before 19.0 the field is groups_id on res.users, menus, views and actions "
     "(ignore if it is a field of your own model)"),
    ("numbercall", "data", r"\bnumbercall\b", None, 18, None,
     "ir.cron.numbercall was removed in 18.0"),
    ("detailed_type", "data", r"\bdetailed_type\b", None, 18, None,
     "product: use type ('consu','service','combo') + is_storable"),
    ("is_storable", "data", r"\bis_storable\b", 18, None, None,
     "before 18.0 use detailed_type='product'"),
    ("ir_model_access_ref", "data", r"['\"]ir\.model\.access['\"]|model=\"ir\.(?:rule|model\.access)\"|['\"]ir\.rule['\"]", None, 20, None,
     "replaced by ir.access in 20.0 (odoo-bin upgrade_code --script 19.4-00-ir-access)"),
    ("ir_access_ref", "data", r"['\"]ir\.access['\"]|model=\"ir\.access\"", 20, None, None,
     "before 20.0 use ir.model.access + ir.rule"),
    # View XML (outside static/)
    ("attrs", "view_xml", r"\sattrs\s*=", None, 17, None,
     "use invisible= / readonly= / required= expressions (column_invisible= in lists)"),
    ("states_attr", "view_xml", r"<(?:field|button)\b[^>]*\sstates\s*=", None, 17, None,
     "use invisible=\"state not in (...)\""),
    ("column_invisible_attr", "view_xml", r"\scolumn_invisible\s*=\s*\"", 17, None, None,
     "on 16.0 use attrs=\"{'column_invisible': ...}\""),
    ("tree_view", "view_xml", r"<tree\b|name=\"view_mode\">[^<]*\btree\b", None, 18, None,
     "use <list> and view_mode list (odoo-bin upgrade_code --script 17.5-01-tree-to-list)"),
    ("list_view", "view_xml", r"<list\b|name=\"view_mode\">[^<]*\blist\b", 18, None, None,
     "before 18.0 use <tree> and view_mode tree"),
    ("oe_chatter", "view_xml", r"\boe_chatter\b", None, 18, None,
     "use <chatter/>"),
    ("chatter_tag", "view_xml", r"<chatter\b", 18, None, None,
     "before 18.0 use <div class=\"oe_chatter\"> with message_follower_ids/activity_ids/message_ids"),
    ("kanban_box", "view_xml", r"t-name=\"kanban-box\"", None, 19, 18,
     "use <t t-name=\"card\">"),
    ("kanban_card", "view_xml", r"t-name=\"card\"", 18, None, None,
     "before 18.0 use <t t-name=\"kanban-box\">"),
    # JavaScript (static/src, static/tests)
    ("qunit", "js", r"\bQUnit\.\w+\s*\(", None, 20, 18,
     "write new JS tests with Hoot (@odoo/hoot); QUnit is legacy in 18.0-19.0 and gone in 20.0"),
    ("hoot", "js", r"['\"]@odoo/hoot", 18, None, None,
     "before 18.0 JS tests use QUnit"),
    ("public_widget", "js", r"\bpublicWidget\b", None, None, 19,
     "19.0+ front-end code uses Interaction classes (@web/public/interaction)"),
    ("interaction", "js", r"['\"]@web/public/interaction['\"]", 19, None, None,
     "before 19.0 use publicWidget"),
    ("owl3_signals", "js", r"import\s*\{[^}]*\b(?:signal|computed|effect)\b[^}]*\}\s*from\s*['\"]@odoo/owl['\"]", 20, None, None,
     "OWL 3 API; 16.0-19.0 run OWL 2 (useState, reactive)"),
]
COMPILED = [(rid, kind, re.compile(rx, re.M), since, until, dep, fix)
            for rid, kind, rx, since, until, dep, fix in RULES]

# Only a two-digit series counts ("17.0.1.0.0"); "1.0" or "2.0.1" carry no series.
MANIFEST_VERSION_RE = re.compile(r"^([1-9]\d)\.0\.")
# Migration scripts deal with the previous version's data on purpose: never scanned.
MIGRATION_DIRS = {"migrations", "upgrades"}
ES_MODULE_RE = re.compile(r"^\s*(?:import|export)\s", re.M)


def read(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read()
    except OSError:
        return ""


def parse_manifest(path):
    try:
        data = ast.literal_eval(read(path))
        return data if isinstance(data, dict) else {}
    except (ValueError, SyntaxError):
        return {}


def manifest_series(manifest):
    match = MANIFEST_VERSION_RE.match(str(manifest.get("version", "")))
    return int(match.group(1)) if match else None


def keep_dirs(dirpath, dirnames):
    """Prune VCS/build folders and vendored static/lib code from os.walk."""
    in_static = os.path.basename(dirpath) == "static"
    dirnames[:] = [d for d in dirnames
                   if d not in SKIP_DIRS and not d.startswith(".") and not (in_static and d == "lib")]


def find_addons(root):
    """Yield (addon_dir, manifest) for every addon under root (root itself may be an addon)."""
    for dirpath, dirnames, filenames in os.walk(root):
        keep_dirs(dirpath, dirnames)
        if "__manifest__.py" in filenames:
            yield dirpath, parse_manifest(os.path.join(dirpath, "__manifest__.py"))
            dirnames[:] = []  # an addon does not contain other addons


def detect(root):
    found = Counter()
    sources = []
    for addon, manifest in find_addons(root):
        series = manifest_series(manifest)
        if series:
            found[series] += 1
    if found:
        sources.append("manifests: " + ", ".join("%d.0 x%d" % (v, n) for v, n in sorted(found.items())))
    release = os.path.join(root, "odoo", "release.py")
    match = re.search(r"^version_info\s*=\s*\((\d+)", read(release), re.M)
    if match:
        found[int(match.group(1))] += 1000
        sources.append("odoo/release.py: %s.0" % match.group(1))
    match = re.search(r"^FROM\s+\S*odoo:(\d{2})", read(os.path.join(root, "Dockerfile")), re.M | re.I)
    if match:
        found[int(match.group(1))] += 100
        sources.append("Dockerfile: odoo:%s" % match.group(1))
    return found, sources


def file_kind(rel):
    parts = rel.replace(os.sep, "/").split("/")
    if rel.endswith(".py"):
        return "py"
    if rel.endswith(".xml"):
        return None if "static" in parts else "view_xml"
    if rel.endswith(".js") and "static" in parts:
        idx = parts.index("static")
        if len(parts) > idx + 1 and parts[idx + 1] in ("src", "tests"):
            return "js"
    return None


def kind_matches(rule_kind, kind):
    return rule_kind == kind or (rule_kind == "data" and kind in ("py", "view_xml"))


def verdict(target, since, until, dep):
    if since and target < since:
        return "error", "not available before %d.0" % since
    if until and target >= until:
        return "error", "no longer works since %d.0" % until
    if dep and target >= dep:
        return "warning", "deprecated since %d.0" % dep
    return None, None


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def check_addon(addon, manifest, target):
    findings = []
    name = os.path.basename(addon.rstrip(os.sep))
    declared = manifest_series(manifest)
    if declared and declared != target:
        findings.append(("error", "__manifest__.py", 1, "manifest_version",
                         "manifest declares %d.0, target is %d.0" % (declared, target),
                         "set version to '%d.0.x.y.z' when the port is done" % target))
    for dirpath, dirnames, filenames in os.walk(addon):
        keep_dirs(dirpath, dirnames)
        if dirpath == addon:
            dirnames[:] = [d for d in dirnames if d not in MIGRATION_DIRS]
        for filename in filenames:
            path = os.path.join(dirpath, filename)
            rel = os.path.relpath(path, addon)
            if filename == "ir.model.access.csv" and target >= 20:
                findings.append(("error", rel, 1, "ir_model_access_csv",
                                 "ir.model.access.csv no longer loads since 20.0",
                                 "use security/ir.access.csv (odoo-bin upgrade_code --script 19.4-00-ir-access)"))
            if filename == "ir.access.csv" and target < 20:
                findings.append(("error", rel, 1, "ir_access_csv",
                                 "ir.access.csv exists only from 20.0",
                                 "use security/ir.model.access.csv and ir.rule records"))
            kind = file_kind(rel)
            if not kind:
                continue
            text = read(path)
            if (kind == "js" and target < 18 and "@odoo-module" not in text
                    and ES_MODULE_RE.search(text)):
                findings.append(("error", rel, 1, "odoo_module_header",
                                 "uses import/export without the /** @odoo-module **/ header (required before 18.0)",
                                 "add /** @odoo-module **/ as the first line"))
            for rid, rule_kind, regex, since, until, dep, fix in COMPILED:
                if not kind_matches(rule_kind, kind):
                    continue
                severity, why = verdict(target, since, until, dep)
                if not severity:
                    continue
                if rid in WARN_ONLY:
                    severity = "warning"
                for match in regex.finditer(text):
                    findings.append((severity, rel, line_of(text, match.start()), rid, why, fix))
    return name, findings


def cmd_detect(args):
    found, sources = detect(args.path)
    if not found:
        print("No Odoo version found under %s (no __manifest__.py with a series, no odoo/release.py, "
              "no Dockerfile FROM odoo:<x>). Ask the user." % args.path)
        return 2
    best = found.most_common(1)[0][0]
    for line in sources:
        print("  " + line)
    if len([v for v in found if v]) > 1:
        print("CONFLICT: several versions found; confirm with the user before going on.")
    print("Detected Odoo version: %d.0" % best)
    if best not in SUPPORTED:
        print("WARNING: %d.0 is outside the supported range 16.0-20.0." % best)
    return 0


def cmd_check(args):
    target_override = None
    if args.version:
        match = re.match(r"^(\d{2})(?:\.\d)?$", args.version)
        if not match:
            print("--version must look like 18.0")
            return 2
        target_override = int(match.group(1))
    results = []
    for addon, manifest in find_addons(args.path):
        target = target_override or manifest_series(manifest)
        if not target:
            results.append((os.path.basename(addon), None, []))
            continue
        name, findings = check_addon(addon, manifest, target)
        results.append((name, target, findings))
    if not results:
        print("No addon (__manifest__.py) found under %s" % args.path)
        return 2
    errors = sum(1 for _, _, f in results for x in f if x[0] == "error")
    skipped = sum(target is None for _, target, _ in results)
    checked = len(results) - skipped
    exit_code = 1 if errors else (2 if args.strict and skipped else 0)
    summary = "%d addon(s) checked, %d skipped" % (checked, skipped)
    if args.json:
        print(json.dumps([{"addon": n, "target": t and "%d.0" % t, "findings": [
            {"severity": s, "file": fl, "line": ln, "rule": r, "why": w, "fix": fx}
            for s, fl, ln, r, w, fx in f]} for n, t, f in results], indent=2))
        if args.strict:
            print(summary, file=sys.stderr)
        return exit_code
    for name, target, findings in results:
        if target is None:
            print("%s: no series in manifest version, pass --version" % name)
            continue
        if target not in SUPPORTED:
            print("%s: target %d.0 is outside 16.0-20.0; rules may not apply" % (name, target))
        print("%s (target %d.0): %d finding(s)" % (name, target, len(findings)))
        for severity, rel, line, rid, why, fix in sorted(findings, key=lambda x: (x[0] != "error", x[1], x[2])):
            print("  %-7s %s:%d [%s] %s -> %s" % (severity.upper(), rel, line, rid, why, fix))
    warnings = sum(1 for _, _, f in results for x in f if x[0] == "warning")
    print("Total: %d error(s), %d warning(s)" % (errors, warnings))
    print(summary)
    return exit_code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")
    p_detect = sub.add_parser("detect", help="detect the Odoo version of a project")
    p_detect.add_argument("path", nargs="?", default=".")
    p_check = sub.add_parser("check", help="find code that does not match the target version")
    p_check.add_argument("path")
    p_check.add_argument("--version", help="target Odoo version, e.g. 18.0 (default: each manifest's series)")
    p_check.add_argument("--strict", action="store_true", help="exit nonzero if any addon has no target series")
    p_check.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "detect":
        return cmd_detect(args)
    if args.command == "check":
        return cmd_check(args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
