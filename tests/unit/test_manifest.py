"""Tests for manifest validation and split leakage."""

import unittest

from screening_core.data.manifest import build_demo_manifest, validate_manifest_rows
from screening_core.data.splits import enforce_person_level_splits
from screening_core.exceptions import ValidationError


class ManifestTests(unittest.TestCase):
    """Manifest validation tests."""

    def test_demo_manifest_validates(self):
        """The fixture manifest has labels and modalities."""

        rows = build_demo_manifest()
        validate_manifest_rows(rows)
        self.assertIn("train", enforce_person_level_splits(rows))

    def test_split_leakage_rejected(self):
        """A participant cannot appear in multiple splits."""

        rows = build_demo_manifest()
        rows[1]["participant_id"] = rows[0]["participant_id"]
        with self.assertRaises(ValidationError):
            enforce_person_level_splits(rows)


if __name__ == "__main__":
    unittest.main()

