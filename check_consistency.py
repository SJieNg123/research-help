"""Run python3 check_consistency.py to compare repeated rules in SKILL.md files."""

from pathlib import Path
import re
import sys

SKILLS = Path(__file__).resolve().parent / "skills"
COMMON = ("find-problem", "validate-problem", "check-scope")


def read(name):
    try:
        return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        sys.exit(f"{name}: {error}")


def section(name, text, heading):
    parts = re.split(rf"(?m)^## {heading}[ \t]*$", text)
    if len(parts) != 2:
        sys.exit(f"{name}: expected one '{heading}' heading")
    body = re.split(r"(?m)^## ", parts[1], maxsplit=1)[0].strip()
    if not body:
        sys.exit(f"{name}: empty '{heading}' section")
    return body


def check(label, copies):
    groups = {}
    for name, text in copies.items():
        groups.setdefault(" ".join(text.split()), []).append(name)
    if len(groups) > 1:
        versions = " | ".join(", ".join(names) for names in groups.values())
        sys.exit(f"{label} differs: {versions}")


if __name__ == "__main__":
    sources, ids, access = {}, {}, {}
    for name in COMMON:
        text = read(name)
        sources[name] = section(name, text, "Check available sources first")
        # Only the first two paragraphs are shared across these skills.
        rules = re.split(r"\n\s*\n", section(name, text, "Traceable decisions"))
        if len(rules) < 2:
            sys.exit(f"{name}: incomplete 'Traceable decisions' section")
        ids[name], access[name] = rules[:2]

    check("Check available sources first", sources)
    check("Traceable decisions (source access)", access)
    check("Traceable decisions (project IDs)", ids)
    rule = " ".join(ids[COMMON[0]].split())
    if " ".join(read("write-paper").split()).count(rule) != 1:
        sys.exit("write-paper: expected one matching project ID rule")
    print("Shared rules match.")
