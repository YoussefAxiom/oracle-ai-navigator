"""Tests for readiness.py. Run with: python -m unittest -v"""
import unittest

from readiness import Assessment, roadmap


class TestReadiness(unittest.TestCase):
    def test_all_max_scores_is_ready(self):
        a = Assessment()
        for d in ["data", "use_case", "skills", "governance", "infrastructure"]:
            a.set(d, 4)
        self.assertAlmostEqual(a.weighted(), 1.0)
        self.assertEqual(a.level(), "ready")

    def test_empty_is_not_ready(self):
        self.assertEqual(Assessment().level(), "not ready")

    def test_invalid_score_rejected(self):
        with self.assertRaises(ValueError):
            Assessment().set("data", 5)

    def test_unknown_dimension_rejected(self):
        with self.assertRaises(KeyError):
            Assessment().set("marketing", 3)

    def test_gaps_prioritise_heaviest_weight(self):
        a = Assessment()
        a.set("data", 0)
        a.set("use_case", 0)
        for d in ["skills", "governance", "infrastructure"]:
            a.set(d, 4)
        self.assertEqual(a.gaps()[0], "data")
        self.assertIn("data", roadmap(a)[0])

    def test_piloting_level(self):
        a = Assessment()
        for d in ["data", "use_case", "skills", "governance", "infrastructure"]:
            a.set(d, 3)
        self.assertEqual(a.level(), "piloting")


if __name__ == "__main__":
    unittest.main()
