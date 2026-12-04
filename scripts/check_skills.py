#!/usr/bin/env python3
"""Check every skill of the marketplace against the rules in CONTRIBUTING.md.

Usage: python3 scripts/check_skills.py [repository-root]

For each plugins/<plugin>/skills/<name>/SKILL.md:
- the file starts with YAML frontmatter, and `name` equals the folder name (lowercase, hyphens,
  at most 64 characters);
- `description` is present, at most 1024 characters, and says when to use the skill
  ("Use for", "Use when" or "Use it");
- SKILL.md is at most 500 lines (move detail to references/);
- every relative Markdown link in the skill's .md files points to an existing file, and to an
  existing heading when it has an #anchor;
- README.md names the skill.

`claude plugin validate` checks the manifests; this script checks the skills themselves.
"""
from pathlib import Path
import re
import sys

MAX_DESCRIPTION = 1024
MAX_LINES = 500
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TRIGGER = re.compile(r"\buse (for|when|it)\b", re.IGNORECASE)
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"^(```|~~~)")


def frontmatter(text):
    """Return the top-level keys of a simple YAML frontmatter block, or None."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    fields, key = {}, None
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if match:
            key, value = match.groups()
            fields[key] = "" if value in (">", ">-", "|", "|-") else value.strip().strip("'\"")
        elif key and line.strip():
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields


def slug(heading):
    """GitHub's anchor for a Markdown heading."""
    text = re.sub(r"[`*_\[\]()]", "", heading.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path):
    found, fenced = set(), False
    for line in path.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and line.startswith("#"):
            found.add(slug(line.lstrip("#")))
    return found


def links(path):
    fenced = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
            if not re.match(r"^(https?:|mailto:|#)", target):
                yield number, target


def check_skill(skill_md, readme):
    errors = []
    folder = skill_md.parent.name
    text = skill_md.read_text(encoding="utf-8")
    fields = frontmatter(text)
    if fields is None:
        return [f"{skill_md}: must start with YAML frontmatter between --- lines"]
    name = fields.get("name", "")
    if name != folder:
        errors.append(f"{skill_md}: name '{name}' must equal the folder name '{folder}'")
    if not NAME.match(folder) or len(folder) > 64:
        errors.append(f"{skill_md}: folder name must be lowercase words joined by hyphens, "
                      "at most 64 characters")
    description = fields.get("description", "")
    if not description:
        errors.append(f"{skill_md}: description is missing")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"{skill_md}: description is {len(description)} characters "
                      f"(at most {MAX_DESCRIPTION})")
    elif not TRIGGER.search(description):
        errors.append(f"{skill_md}: description must say when to use the skill "
                      "(\"Use for ...\" with the phrases people type)")
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"{skill_md}: {lines} lines (at most {MAX_LINES}); "
                      "move detail to references/")
    if f"`{folder}`" not in readme:
        errors.append(f"{skill_md}: README.md does not list `{folder}`")
    for document in sorted(skill_md.parent.rglob("*.md")):
        for number, target in links(document):
            file_part, _, anchor = target.partition("#")
            destination = (document.parent / file_part).resolve() if file_part else document
            if not destination.exists():
                errors.append(f"{document}:{number}: link to missing file '{target}'")
            elif anchor and destination.suffix == ".md" and anchor not in anchors(destination):
                errors.append(f"{document}:{number}: link to missing heading '{target}'")
    return errors


def main(root):
    root = Path(root)
    readme = (root / "README.md").read_text(encoding="utf-8")
    skills = sorted(root.glob("plugins/*/skills/*/SKILL.md"))
    errors = [error for skill in skills for error in check_skill(skill, readme)]
    for error in errors:
        print(error)
    if errors:
        print(f"\n{len(errors)} problem(s) in {len(skills)} skills. See CONTRIBUTING.md.")
        return 1
    print(f"{len(skills)} skills checked: names, descriptions, size, links, README.")
    print("Not checked: whether the skill triggers on its phrases or gives good results "
          "(see the evals).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]))
