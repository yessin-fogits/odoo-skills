#!/usr/bin/env python3
"""Find data that should not be published in this public repository.

Scans tracked text files (or the files given as arguments) for real-looking emails, Tunisian tax
IDs (matricule fiscal), IBANs, private IP addresses and secrets. Exits with 1 when something is
found. Invented examples are allowed: use example.com / example.org / example.tn addresses,
or put "private-data: ok" on the line to accept a false positive.
"""
import re
import subprocess
import sys
from pathlib import Path

ALLOW_MARKER = "private-data: ok"
ALLOWED_EMAIL_DOMAINS = ("example.com", "example.org", "example.net", "example.tn",
                         "anthropic.com", "odoo.com", "users.noreply.github.com")
TEXT_SUFFIXES = {".md", ".py", ".json", ".xml", ".csv", ".txt", ".yml", ".yaml", ".js",
                 ".scss", ".html", ".toml", ".cfg", ".ini", ""}

CHECKS = [
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}\b")),
    # Matricule fiscal: 7 digits, check letter, VAT code, category, 3-digit branch.
    ("Tunisian tax ID", re.compile(r"\b\d{7}(?:[ /.-]?[A-Z]){3}[ /.-]?\d{3}\b")),
    ("IBAN", re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}(?: ?[A-Z0-9]{1,4})?\b")),
    ("private IP address", re.compile(
        r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")),
    ("secret or token", re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9_-]{20,}"
        r"|AKIA[0-9A-Z]{16}|xox[abpr]-[A-Za-z0-9-]{10,})\b")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]


def files_to_scan(arguments):
    if arguments:
        return [Path(a) for a in arguments]
    listed = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True)
    return [Path(line) for line in listed.stdout.splitlines()]


def findings(path):
    if path.suffix not in TEXT_SUFFIXES or not path.is_file():
        return
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        return
    for number, line in enumerate(lines, 1):
        if ALLOW_MARKER in line:
            continue
        for label, pattern in CHECKS:
            for match in pattern.finditer(line):
                value = match.group(0)
                if label == "email address" and value.lower().endswith(ALLOWED_EMAIL_DOMAINS):
                    continue
                yield number, label, value


def main(arguments):
    problems = 0
    for path in files_to_scan(arguments):
        for number, label, value in findings(path):
            problems += 1
            print(f"{path}:{number}: possible {label}: {value}")
    if problems:
        print(f"\n{problems} possible private value(s). Replace them with invented data, or add "
              f"'{ALLOW_MARKER}' to the line if it is a false positive.")
        return 1
    print("No private data found.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
