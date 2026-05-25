"""Tests for safety gate report blocking."""

import unittest

from screening_core.clinical.safety import evaluate_safety


class SafetyGateTests(unittest.TestCase):
    """Safety gate tests."""

    def test_suicide_item_blocks_report(self):
        """Positive PHQ-9 item 9 blocks LLM report generation."""

        flags = evaluate_safety({"suicide_item_positive": True}, [])
        self.assertFalse(flags.report_generation_allowed)
        self.assertTrue(flags.requires_immediate_human_review)

    def test_self_harm_language_blocks_report(self):
        """Self-harm language blocks report generation."""

        flags = evaluate_safety({}, [{"speaker": "participant", "text": "I might hurt myself"}])
        self.assertFalse(flags.report_generation_allowed)


if __name__ == "__main__":
    unittest.main()

