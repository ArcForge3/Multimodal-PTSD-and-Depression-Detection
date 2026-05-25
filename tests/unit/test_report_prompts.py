"""Tests for report prompts and guardrails."""

import unittest
from pathlib import Path

from screening_core.reporting.guardrails import review_report_text


class ReportPromptTests(unittest.TestCase):
    """Report prompt and guardrail tests."""

    def test_prompt_contains_required_constraints(self):
        """System prompt includes diagnosis and deterministic-claim bans."""

        text = Path("src/screening_core/reporting/prompts/report_system.j2").read_text(encoding="utf-8").lower()
        self.assertIn("must not diagnose", text)
        self.assertIn("never say facial expression", text)

    def test_guardrail_rejects_diagnostic_language(self):
        """Guardrail rejects diagnostic claims."""

        review = review_report_text("This screening report says the person has PTSD.")
        self.assertFalse(review["passed"])


if __name__ == "__main__":
    unittest.main()

