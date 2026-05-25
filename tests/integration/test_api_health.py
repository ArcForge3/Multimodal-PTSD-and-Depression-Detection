"""API health helper tests."""

import unittest

from inference.app.routes.health import health_payload, version_payload


class ApiHealthTests(unittest.TestCase):
    """API health tests."""

    def test_health_and_version(self):
        """Health and version helpers return stable payloads."""

        self.assertEqual(health_payload()["status"], "ok")
        self.assertIn("model_version", version_payload())


if __name__ == "__main__":
    unittest.main()

