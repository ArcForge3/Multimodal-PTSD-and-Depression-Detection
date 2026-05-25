"""Integration test for preprocessing and smoke training."""

import unittest

from screening_core.preprocessing.pipeline import preprocess_session
from screening_core.training.trainer import train_smoke


class PreprocessToTrainTests(unittest.TestCase):
    """Preprocess-to-train smoke tests."""

    def test_preprocess_and_train_smoke(self):
        """Mocked preprocessing and training return artifacts metadata."""

        processed = preprocess_session({"session_id": "s1", "audio_path": "/mock/audio.wav"})
        self.assertIn("features_hash", processed)
        metrics = train_smoke("/tmp/ptsd_depression_test_run", "multitask")
        self.assertEqual(metrics["task"], "multitask")


if __name__ == "__main__":
    unittest.main()

