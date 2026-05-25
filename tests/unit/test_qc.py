"""Tests for preprocessing QC and cache behavior."""

import unittest

from screening_core.preprocessing.cache import hash_payload
from screening_core.preprocessing.qc import summarize_qc
from screening_core.preprocessing.transcript import filter_participant_turns


class QcTests(unittest.TestCase):
    """Preprocessing unit tests."""

    def test_participant_filter_removes_prompts(self):
        """Only participant turns remain after filtering."""

        turns = [
            {"speaker": "interviewer", "text": "Prompt"},
            {"speaker": "participant", "text": "Answer"},
        ]
        self.assertEqual(filter_participant_turns(turns), [{"speaker": "participant", "text": "Answer"}])

    def test_qc_and_hash_are_deterministic(self):
        """QC flags missing modalities and hash is stable."""

        self.assertIn("audio", summarize_qc([], None, None)["missing_modalities"])
        self.assertEqual(hash_payload({"a": 1}), hash_payload({"a": 1}))


if __name__ == "__main__":
    unittest.main()

