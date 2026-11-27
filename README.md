# Learning How to Learn

<p align="center">
  <img src="assets/learning-how-to-learn-banner.png" alt="Learning How to Learn skill banner" width="100%">
</p>

A Claude Skill for evidence-based research, structured learning, interactive teaching, deliberate practice, verification, and bounded competence assessment.

## Version

**3.0.0** — unified and refined release combining the V2 and V3 development work.

## Installation

This repository is the Skill folder: `SKILL.md`, `references/`, `scripts/`, and `assets/` are at its root.

1. Download or clone this repository.
2. Keep the folder name `learning-how-to-learn` when packaging it for a Skill host that expects that name.
3. Zip the `learning-how-to-learn` folder itself, including `SKILL.md` and its supporting directories.
4. Upload and enable the ZIP in the Skills interface available in your Claude environment.
5. Run the manual trigger checks in `trigger-tests.md`.

Installation and availability can vary by Claude product and workspace. Consult the current official Claude Skills documentation for the environment you use.

## Capabilities

- Autonomous, evidence-based research and synthesis.
- Source evaluation, counter-evidence, and uncertainty handling.
- Knowledge maps and prerequisite sequencing.
- Interactive teaching, retrieval practice, and spaced review.
- Domain-appropriate exercises and deliberate practice.
- Verification and competence assessment using bounded L1–L4 descriptions.
- Research reports with traceable references.
- Safety gates, error recovery, and honest reporting of tool limitations.

## Repository structure

```text
.
├── SKILL.md
├── README.md
├── trigger-tests.md
├── assets/
│   ├── learning-how-to-learn-banner.png
│   └── report-template.md
├── references/
│   ├── error-handling.md
│   ├── knowledge-mapping.md
│   ├── learning-science.md
│   ├── mastery-assessment.md
│   ├── practical-learning.md
│   ├── quality-assurance.md
│   ├── report-standard.md
│   ├── research-methodology.md
│   └── source-evaluation.md
├── scripts/
│   └── validate_report.py
└── tests/
    └── test_validate_report.py
```

## Validate a report

Use Python 3.10 or later. No third-party packages are required.

Check that the blank template has the expected structure:

```bash
python scripts/validate_report.py --template assets/report-template.md
```

Check a completed report:

```bash
python scripts/validate_report.py --report path/to/report.md
```

Run the validator's automated tests:

```bash
python -m unittest discover -s tests -v
```

The validator checks Markdown structure, required sections, empty sections, unresolved placeholders, and direct links in the references section. It does **not** verify factual accuracy, source authenticity, citation correctness, or actual competence.

## Limitations

The Skill is procedural guidance. It does not itself provide web search, browser access, code execution, persistent memory, professional credentials, or guaranteed mastery. It can use only the capabilities available in its host environment. Research coverage and conclusions must reflect the sources and tools actually accessed.

## Manual activation tests

See [trigger-tests.md](trigger-tests.md) for positive and negative activation examples.

## Release notes

See [CHANGELOG.md](CHANGELOG.md) for version history.
