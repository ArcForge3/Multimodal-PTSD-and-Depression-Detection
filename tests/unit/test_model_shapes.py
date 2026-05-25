"""Tests for branch and fusion model contracts."""

import unittest

from screening_core.models.fusion import LateFusionMLP
from screening_core.models.questionnaire import QuestionnaireEncoder


class ModelShapeTests(unittest.TestCase):
    """Model contract tests."""

    def test_questionnaire_embedding_shape(self):
        """Questionnaire encoder returns two core normalized features."""

        emb = QuestionnaireEncoder().encode({"phq9_total": 5, "pcl5_total": 16})
        self.assertEqual(len(emb), 2)

    def test_fusion_outputs_scores(self):
        """Late fusion returns depression, PTSD, and uncertainty."""

        result = LateFusionMLP().predict({"questionnaire": {"depression": 0.5, "ptsd": 0.4, "available": True}}, {})
        self.assertIn("depression", result)
        self.assertIn("ptsd", result)
        self.assertIn("uncertainty", result)


if __name__ == "__main__":
    unittest.main()

