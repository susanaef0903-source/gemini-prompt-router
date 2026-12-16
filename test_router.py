import unittest
from router import choose, replay


class RoutingTests(unittest.TestCase):
    def test_threshold(self):
        self.assertEqual(choose(0.7, 0.7), "fast")
        self.assertEqual(choose(0.699, 0.7), "reasoning")

    def test_invalid(self):
        for value in [-1, 1.5, float("nan")]:
            with self.assertRaises(ValueError):
                choose(0.5, value)
            with self.assertRaises(ValueError):
                choose(value, 0.5)

    def test_recorded_switch(self):
        rows = replay()
        self.assertEqual(len(rows), 4)
        a, b = rows[-2:]
        self.assertEqual(a["prompt"], b["prompt"])
        self.assertEqual(a["p_fast"], b["p_fast"])
        self.assertEqual([a["tier"], b["tier"]], ["fast", "reasoning"])
