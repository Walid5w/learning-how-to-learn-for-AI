#!/usr/bin/env python3
"""Structural validator for a Learning How to Learn Markdown report.

Checks structure only: it does not verify facts, source authenticity or citations.
Works for reports written in English, Arabic or French.
Exit code 0 = no warnings, 1 = warnings, 2 = usage/file error.
"""
from pathlib import Path
import re
import sys

REF_HEADINGS = ("references", "sources", "bibliography", "المراجع", "المصادر", "références", "bibliographie")
PLACEHOLDER = re.compile(r"\bTODO\b|\bTBD\b|\[insert|\[title|\[research or learning|\[اكتب|\[à compléter", re.I)
URL = re.compile(r"https?://[^\s)>\]]+")


def normalize_heading(heading: str) -> str:
    """Lowercase a heading and strip numbering, emphasis marks and trailing colons.

    '15. **References**' -> 'references'
    """
    h = re.sub(r"^\s*\d+[.)]\s*", "", heading)
    h = re.sub(r"[*_`]", "", h)
    return h.strip(" :").lower()


def sections(content: str):
    """Return list of (heading, body) for each level-2 section."""
    parts = re.split(r"^##\s+(.+?)\s*$", content, flags=re.M)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts) - 1, 2)]


def validate(path: Path) -> list[str]:
    if not path.exists() or not path.is_file():
        return [f"File not found: {path}"]
    content = path.read_text(encoding="utf-8")
    issues = []

    if not re.search(r"^#\s+\S", content, flags=re.M):
        issues.append("Missing a level-1 title (# ...).")
    secs = sections(content)
    if len(secs) < 3:
        issues.append("Fewer than 3 level-2 sections (## ...); structure looks incomplete.")
    if len(content.split()) < 60:
        issues.append("Report is very short; confirm this matches the requested depth.")

    for heading, body in secs:
        if len(body.strip()) < 15:
            issues.append(f"Empty or near-empty section: '{heading}'.")

    if PLACEHOLDER.search(content):
        issues.append("Unresolved placeholders found (TODO / TBD / [insert ...]).")

    ref = [(h, b) for h, b in secs if normalize_heading(h) in REF_HEADINGS]
    if not ref:
        issues.append("No References/Sources section found (references, المراجع, références...).")
    elif not URL.search(ref[-1][1]):
        issues.append("References section has no direct links; add traceable source details.")

    return issues


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_report.py report.md")
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"File not found: {path}")
        return 2
    issues = validate(path)
    if issues:
        print("Validation warnings:")
        for i in issues:
            print(f"- {i}")
        return 1
    print("Basic structural checks passed. This does not verify factual accuracy or citations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
