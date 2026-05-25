"""Integration tests for inference contract."""

import unittest

from screening_core.inference.batch import demo_request
from screening_core.inference.predictor import ScreeningPredictor
from screening_core.schemas import to_dict


class InferenceContractTests(unittest.TestCase):
    """Inference output contract tests."""

    def test_predictor_returns_required_fields(self):
        """Predictor preserves scores, questionnaire, QC, and safety fields."""

        result = to_dict(ScreeningPredictor().predict(demo_request()))
        self.assertIn("scores", result)
        self.assertIn("questionnaire", result)
        self.assertIn("data_quality", result)
        self.assertIn("safety_flags", result)


if __name__ == "__main__":
    unittest.main()

