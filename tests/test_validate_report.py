"""Unit tests for scripts/validate_report.py."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_report import validate_report, validate_template  # noqa: E402


class TemplateValidationTests(unittest.TestCase):
    def test_repository_template_is_valid_even_when_sections_are_blank(self):
        template = (ROOT / "assets" / "report-template.md").read_text(encoding="utf-8")
        self.assertEqual(validate_template(template), [])

    def test_missing_required_heading_is_reported(self):
        issues = validate_template("# Title\n\n**Date:**\n")
        self.assertTrue(any("Missing section" in issue for issue in issues))

    def test_duplicate_headings_are_reported(self):
        template = (ROOT / "assets" / "report-template.md").read_text(encoding="utf-8")
        template += "\n## References\n"
        self.assertTrue(any("Duplicate section" in issue for issue in validate_template(template)))


class ReportValidationTests(unittest.TestCase):
    def make_report(self, references="https://example.org/source"):
        return f"""# Example Research Report

## Executive Summary
This report summarizes the principal findings and limitations of the research. It also explains the scope, methods, evidence quality, and unresolved questions.

## Methodology
The research question was defined and relevant primary and secondary sources were reviewed.

## Findings
The available evidence supports the main conclusion, while important limitations remain.

## References
- Example source: {references}
"""

    def test_valid_report_passes_structural_checks(self):
        self.assertEqual(validate_report(self.make_report()), [])

    def test_empty_section_is_reported(self):
        report = self.make_report().replace(
            "## Findings\nThe available evidence supports the main conclusion, while important limitations remain.",
            "## Findings\n"
        )
        self.assertTrue(any("Empty or near-empty section" in issue for issue in validate_report(report)))

    def test_placeholder_is_reported(self):
        self.assertTrue(any("placeholders" in issue.lower() for issue in validate_report(self.make_report() + "\nTODO: finish")))

    def test_missing_reference_link_is_reported(self):
        self.assertTrue(any("direct HTTP(S) links" in issue for issue in validate_report(self.make_report("Source title only"))))

    def test_missing_references_section_is_reported(self):
        report = self.make_report().replace("## References\n- Example source: https://example.org/source\n", "")
        self.assertTrue(any("No References" in issue for issue in validate_report(report)))


if __name__ == "__main__":
    unittest.main()
