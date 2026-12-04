#!/usr/bin/env python3
"""Check that a change to a plugin bumps its version, as CONTRIBUTING.md asks.

Usage: python3 scripts/check_versions.py <base-ref>   (for example origin/main)

For every plugin with changed files since <base-ref>, the plugin's version must be higher than on
<base-ref>, and the marketplace version must be higher too. A new plugin only needs the
marketplace bump, and so does a removed or renamed one (its old folder is gone).
"""
import json
import os
import subprocess
import sys


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def version_at(ref, path):
    try:
        return json.loads(git("show", f"{ref}:{path}"))["version"]
    except subprocess.CalledProcessError:
        return None


def current_version(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)["version"]


def as_tuple(version):
    return tuple(int(part) for part in version.split("."))


def main(base):
    changed = git("diff", "--name-only", f"{base}...HEAD").split()
    plugins = sorted({path.split("/")[1] for path in changed
                      if path.startswith("plugins/") and path.count("/") >= 2})
    errors, removed = [], []
    for plugin in plugins:
        manifest = f"plugins/{plugin}/.claude-plugin/plugin.json"
        before = version_at(base, manifest)
        if before is None:
            continue
        if not os.path.exists(manifest):
            removed.append(plugin)
            continue
        after = current_version(manifest)
        if as_tuple(after) <= as_tuple(before):
            errors.append(f"{plugin}: files changed but version is still {after} "
                          f"(bump {manifest})")
    if plugins:
        manifest = ".claude-plugin/marketplace.json"
        before, after = version_at(base, manifest), current_version(manifest)
        if before and as_tuple(after) <= as_tuple(before):
            errors.append(f"marketplace: plugins changed but version is still {after} "
                          f"(bump {manifest})")
    for error in errors:
        print(error)
    if not errors:
        bumped = [plugin for plugin in plugins if plugin not in removed]
        print("Versions bumped for: " + (", ".join(bumped) or "no plugin changed"))
        if removed:
            print("Removed or renamed: " + ", ".join(removed))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "origin/main"))
