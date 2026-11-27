#!/usr/bin/env python3
"""Structural validator for Learning How to Learn Markdown files."""

from pathlib import Path
import argparse
import re
import sys

REQUIRED_SECTIONS = [
    "executive summary", "research scope", "methodology",
    "source analysis", "evidence synthesis", "knowledge architecture",
    "detailed explanation", "practical applications", "critical analysis",
    "assessment", "competence evaluation", "knowledge gaps",
    "next learning steps", "references",
]

REF_HEADINGS = {
    "references", "sources", "bibliography",
    "المراجع", "المصادر", "références", "bibliographie"
}

PLACEHOLDER = re.compile(
    r"\bTODO\b|\bTBD\b|\[insert|\[title|"
    r"\[research or learning|\[اكتب|\[à compléter",
    re.I
)
URL = re.compile(r"https?://[^\s)>\]]+")


def normalize_heading(heading):
    heading = re.sub(r"^\s*\d+[.)]\s*", "", heading)
    heading = re.sub(r"[*_`]", "", heading)
    return heading.strip(" :").lower()


def sections(content):
    parts = re.split(r"^##\s+(.+?)\s*$", content, flags=re.M)
    return [
        (parts[i].strip(), parts[i + 1])
        for i in range(1, len(parts) - 1, 2)
    ]


def validate_template(content):
    issues = []

    if not re.search(r"^#\s+\S", content, flags=re.M):
        issues.append("Missing level-1 title.")

    headings = [normalize_heading(h) for h, _ in sections(content)]

    for required in REQUIRED_SECTIONS:
        if required not in headings:
            issues.append(f"Missing section: {required}")

    if len(headings) != len(set(headings)):
        issues.append("Duplicate sections found.")

    for field in ("Date", "Language", "Scope", "Depth", "Mode"):
        if not re.search(rf"^\*\*{field}:\*\*", content, flags=re.M):
            issues.append(f"Missing metadata field: {field}")

    return issues


def validate_report(content):
    issues = []
    if not re.search(r"^#\s+\S", content, flags=re.M):
        issues.append("Missing level-1 title.")

    secs = sections(content)

    if len(secs) < 3:
        issues.append("Fewer than 3 level-2 sections.")

    if len(content.split()) < 60:
        issues.append("Report is very short.")

    for heading, body in secs:
        if len(body.strip()) < 15:
            issues.append(f"Empty or near-empty section: '{heading}'.")

    if PLACEHOLDER.search(content):
        issues.append("Unresolved placeholders found.")

    refs = [
        body for heading, body in secs
        if normalize_heading(heading) in REF_HEADINGS
    ]

    if not refs:
        issues.append("No References/Sources section found.")
    elif not URL.search(refs[-1]):
        issues.append("References section has no direct links.")

    return issues


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--template", action="store_true")
    group.add_argument("--report", action="store_true")
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"File not found: {args.file}")
        return 2

    content = args.file.read_text(encoding="utf-8")

    is_template = args.template or (
        not args.report
        and "[Research or Learning Report Title]" in content
    )

    mode = "template" if is_template else "report"
    issues = validate_template(content) if is_template else validate_report(content)

    if issues:
        print(f"Validation warnings ({mode}):")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Basic {mode} structural checks passed.")
    print("Factual accuracy and citation authenticity are not verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
