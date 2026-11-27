#!/usr/bin/env python3
"""Validate the structure of Learning How to Learn Markdown templates and reports.

This tool performs structural checks only. It does not verify facts, sources,
citation authenticity, or a learner's competence.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = (
    "executive summary",
    "research scope",
    "methodology",
    "source analysis",
    "evidence synthesis",
    "knowledge architecture",
    "detailed explanation",
    "practical applications",
    "critical analysis",
    "assessment",
    "competence evaluation",
    "knowledge gaps",
    "next learning steps",
    "references",
)

REFERENCE_HEADINGS = {
    "references", "sources", "bibliography",
    "المراجع", "المصادر", "références", "bibliographie",
}
METADATA_FIELDS = ("Date", "Language", "Scope", "Depth", "Mode")
PLACEHOLDER = re.compile(
    r"\b(?:TODO|TBD|FIXME|XXX)\b|"
    r"\[(?:insert|title|research or learning|اكتب|à compléter)[^\]]*\]",
    re.IGNORECASE,
)
URL = re.compile(r"https?://[^\s)>\]]+", re.IGNORECASE)


def normalize_heading(heading: str) -> str:
    """Normalize a Markdown heading for comparisons."""
    heading = re.sub(r"^\s*\d+[.)]\s*", "", heading)
    heading = re.sub(r"[*_`]", "", heading)
    return heading.strip(" :").casefold()


def extract_sections(content: str) -> list[tuple[str, str]]:
    """Return level-two Markdown sections and their bodies."""
    matches = list(re.finditer(r"^##\s+(.+?)\s*$", content, flags=re.MULTILINE))
    result = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(content)
        result.append((match.group(1).strip(), content[match.end():end]))
    return result


def has_title(content: str) -> bool:
    return bool(re.search(r"^#\s+\S", content, flags=re.MULTILINE))


def validate_template(content: str) -> list[str]:
    issues: list[str] = []
    if not has_title(content):
        issues.append("Missing level-1 title.")

    headings = [normalize_heading(name) for name, _ in extract_sections(content)]
    for required in REQUIRED_SECTIONS:
        if required not in headings:
            issues.append(f"Missing section: '{required}'.")

    duplicates = sorted({name for name in headings if headings.count(name) > 1})
    if duplicates:
        issues.append("Duplicate section(s): " + ", ".join(duplicates) + ".")

    for field in METADATA_FIELDS:
        if not re.search(rf"^\*\*{re.escape(field)}:\*\*", content, flags=re.MULTILINE):
            issues.append(f"Missing metadata field: '{field}'.")

    return issues


def validate_report(content: str) -> list[str]:
    issues: list[str] = []
    if not has_title(content):
        issues.append("Missing level-1 title.")

    sections = extract_sections(content)
    if len(sections) < 3:
        issues.append("Fewer than 3 level-2 sections.")

    if len(content.split()) < 60:
        issues.append("Report is very short (fewer than 60 words).")

    for heading, body in sections:
        # A section with fewer than 15 non-whitespace characters is likely empty.
        if len(body.strip()) < 15:
            issues.append(f"Empty or near-empty section: '{heading}'.")

    if PLACEHOLDER.search(content):
        issues.append("Unresolved placeholders found.")

    reference_bodies = [
        body for heading, body in sections
        if normalize_heading(heading) in REFERENCE_HEADINGS
    ]
    if not reference_bodies:
        issues.append("No References/Sources section found.")
    elif not URL.search("\n".join(reference_bodies)):
        issues.append("References section has no direct HTTP(S) links.")

    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check Markdown report structure (not factual accuracy or citations)."
    )
    parser.add_argument("file", type=Path, help="Markdown file to validate")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--template", action="store_true", help="validate template structure")
    modes.add_argument("--report", action="store_true", help="validate a completed report")
    args = parser.parse_args(argv)

    if not args.file.is_file():
        print(f"File not found: {args.file}", file=sys.stderr)
        return 2

    try:
        content = args.file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        print(f"Could not read file: {exc}", file=sys.stderr)
        return 2

    # Auto-detect the canonical blank template unless report mode is explicit.
    is_template = args.template or (
        not args.report and "[Research or Learning Report Title]" in content
    )
    mode = "template" if is_template else "report"
    issues = validate_template(content) if is_template else validate_report(content)

    if issues:
        print(f"Validation warnings ({mode}):")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Basic {mode} structural checks passed.")
    print("Factual accuracy, source authenticity, and citation correctness are not verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
