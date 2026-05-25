"""Tests for clinical instrument scoring."""

import unittest

from screening_core.clinical.instruments import score_pc_ptsd5, score_pcl5, score_phq8, score_phq9


class InstrumentTests(unittest.TestCase):
    """Clinical scoring unit tests."""

    def test_phq9_scores_item_9(self):
        """PHQ-9 preserves total and suicidality item flag."""

        result = score_phq9([0, 1, 2, 0, 1, 1, 0, 0, 1])
        self.assertEqual(result["phq9_total"], 6)
        self.assertTrue(result["suicide_item_positive"])

    def test_phq8_and_ptsd_scores(self):
        """PHQ-8, PC-PTSD-5, and PCL-5 produce expected totals."""

        self.assertEqual(score_phq8([0, 1, 2, 0, 1, 1, 0, 0])["phq8_total"], 5)
        self.assertEqual(score_pc_ptsd5(True, [1, 0, 1, 0, 1])["pc_ptsd5_total"], 3)
        pcl = score_pcl5([0, 1, 2, 3, 0, 1, 0, 2, 1, 0, 0, 1, 1, 0, 0, 1, 2, 1, 0, 0])
        self.assertEqual(pcl["pcl5_total"], 16)
        self.assertEqual(pcl["cluster_scores"]["ptsd_reexperiencing"], 6)


if __name__ == "__main__":
    unittest.main()

