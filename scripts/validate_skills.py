#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md: frontmatter, naming, required sections.

Standard library only. Exit 0 = all valid, 1 = problems found.
Usage: python3 scripts/validate_skills.py [repo-root]
"""
import re, sys
from pathlib import Path

REQUIRED_SECTIONS = ["## When to use", "## Inputs", "## Steps",
                     "## Output format", "## Guardrails"]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields

def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    skill_files = sorted((root / "skills").glob("*/SKILL.md"))
    problems, names = [], set()
    if len(skill_files) < 8:
        problems.append(f"only {len(skill_files)} skills found, need at least 8")
    for f in skill_files:
        text = f.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            problems.append(f"{f}: missing frontmatter"); continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not NAME_RE.match(name):
            problems.append(f"{f}: name {name!r} is not kebab-case")
        if name != f.parent.name:
            problems.append(f"{f}: name {name!r} != folder {f.parent.name!r}")
        if name in names:
            problems.append(f"{f}: duplicate name {name!r}")
        names.add(name)
        if len(desc) < 40:
            problems.append(f"{f}: description too short ({len(desc)} chars)")
        for section in REQUIRED_SECTIONS:
            if section not in text:
                problems.append(f"{f}: missing section {section!r}")
    if problems:
        print("INVALID:")
        for p in problems: print(" -", p)
        return 1
    print(f"OK: {len(skill_files)} skills valid")
    for f in skill_files: print(" -", f.parent.name)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
