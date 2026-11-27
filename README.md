# Learning How to Learn

<p align="center">
  <img
    src="assets/learning-how-to-learn-banner.png"
    alt="Learning How to Learn skill banner"
    width="100%"
  />
</p>


A universal Claude Skill for structured research, knowledge acquisition, interactive teaching, practical learning, verification, and evidence-based competence assessment.

## Banner image

The repository banner is stored at `assets/learning-how-to-learn-banner.png`.
Keep this image path unchanged so it displays correctly on the GitHub repository page.

## Installation

1. Keep the directory name `learning-how-to-learn`.
2. Zip the folder itself (not just its contents).
3. Upload the ZIP using the Skills interface supported by your Claude environment.
4. Enable the skill.
5. Test activation with a substantial learning request.

Availability and installation steps can differ by Claude product and workspace configuration. Follow the current official Claude Skills documentation for your environment.

## Main capabilities

- Autonomous research and synthesis.
- Interactive user teaching.
- Evidence and source evaluation.
- Knowledge mapping and prerequisite sequencing.
- Domain-appropriate practice.
- Competence assessment with explicit evidence.
- Focused, Standard, and Comprehensive work depths.
- Detailed reports in the user's language.
- Safety and uncertainty handling.

## Structure

- `SKILL.md`: activation metadata and core workflow.
- `references/`: detailed procedural modules loaded as needed.
- `scripts/validate_report.py`: basic Markdown report structure check.
- `assets/report-template.md`: optional report template.

## Important limitations

This Skill does not itself provide web search, browser access, code execution, persistent memory, or professional credentials. It uses only capabilities available in the host environment. It cannot guarantee mastery or permanent learning.

## Validation

Run (requires code execution):

```bash
python learning-how-to-learn/scripts/validate_report.py path/to/report.md
```

The validator checks basic structure only (title, sections, empty sections, placeholders, a References section with links). It does not verify source authenticity, factual correctness, or competence.

## Repository layout

```
README.md                  <- for human visitors (this file)
trigger-tests.md           <- manual triggering tests
learning-how-to-learn/     <- the skill folder (no README.md inside)
```

## Version

1.1.0 - Trigger phrases added to the description (EN/AR/FR) with negative triggers; README moved out of the skill folder; stronger report validator.
