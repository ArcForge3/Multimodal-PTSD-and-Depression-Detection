"""Integration tests for mock report generation."""

import unittest

from screening_core.inference.batch import demo_request
from screening_core.inference.predictor import ScreeningPredictor
from screening_core.reporting.generator import generate_candidate_report


class ReportGenerationMockTests(unittest.TestCase):
    """Report generation tests."""

    def test_mock_report_generated(self):
        """Safe requests receive a mock report."""

        output = ScreeningPredictor().predict(demo_request())
        result = generate_candidate_report(output)
        self.assertTrue(result["report_generation_allowed"])
        self.assertIn("report", result)

    def test_blocked_report_returns_fixed_message(self):
        """Unsafe requests receive fixed escalation messaging."""

        request = demo_request()
        request.questionnaires.phq9.items[-1] = 1
        output = ScreeningPredictor().predict(request)
        result = generate_candidate_report(output)
        self.assertFalse(result["report_generation_allowed"])
        self.assertIn("988", result["fixed_message"])


if __name__ == "__main__":
    unittest.main()

