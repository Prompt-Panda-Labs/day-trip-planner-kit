#!/usr/bin/env python3
"""Fail if personal details would be committed.

Checks every tracked or staged file, and (with --history) every past commit, for:
  1. Terms you list in .private-terms.txt (one per line, git-ignored):
     your street, estate, condo, clinic, booking references, names...
  2. Every string value in profile/trip-profile.yaml (git-ignored), if present.
  3. Generic patterns: phone numbers and email addresses not on the allow-list.

Run it before every push:
  python3 scripts/privacy_check.py --history
"""
from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWED_EMAILS = {"you@example.com", "someone@example.com"}
PHONE = re.compile(r"(?<![\w-])\+\d{2}[\s-]?\d{1,4}[\s-]?\d{3,4}[\s-]?\d{3,4}\b")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
MIN_TERM = 4  # ignore very short profile values like "3" or "SGD"


def private_terms() -> set[str]:
    terms: set[str] = set()
    f = ROOT / ".private-terms.txt"
    if f.exists():
        terms |= {l.strip() for l in f.read_text().splitlines() if l.strip() and not l.startswith("#")}
    prof = ROOT / "profile" / "trip-profile.yaml"
    if prof.exists():
        import yaml

        def walk(x):
            if isinstance(x, dict):
                for v in x.values():
                    yield from walk(v)
            elif isinstance(x, list):
                for v in x:
                    yield from walk(v)
            elif isinstance(x, str):
                yield x

        terms |= {s for s in walk(yaml.safe_load(prof.read_text()) or {}) if len(s) >= MIN_TERM}
    return {t for t in terms if len(t) >= MIN_TERM}


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout


def scan(label: str, text: str, terms: set[str], hits: list[str]) -> None:
    low = text.lower()
    for t in terms:
        if t.lower() in low:
            hits.append(f"{label}: private term '{t}'")
    for m in PHONE.findall(text):
        hits.append(f"{label}: phone-like number '{m}'")
    for m in EMAIL.findall(text):
        if m.lower() not in ALLOWED_EMAILS and not m.lower().endswith("users.noreply.github.com"):
            hits.append(f"{label}: email address '{m}'")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--history", action="store_true", help="also scan every past commit")
    a = ap.parse_args()
    terms = private_terms()
    hits: list[str] = []

    files = set(git("ls-files", "--cached", "--others", "--exclude-standard").split())
    for name in sorted(files):
        p = ROOT / name
        if p.is_file() and p.suffix not in {".png", ".jpg", ".jpeg", ".gif"}:
            scan(name, p.read_text(errors="ignore"), terms, hits)
        scan(f"filename {name}", name, terms, hits)

    if a.history:
        scan("git history", git("log", "--all", "-p", "--format=%an %ae %s %b"), terms, hits)

    print(f"Checked {len(files)} files against {len(terms)} private terms"
          + (" and full git history." if a.history else "."))
    if hits:
        print("\nFOUND POSSIBLE PERSONAL DETAILS:")
        print("\n".join(f"  - {h}" for h in sorted(set(hits))))
        return 1
    print("No personal details found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
