"""Tests for the learning-plan example."""

import unittest

from app import count_topics


class CountTopicsTests(unittest.TestCase):
    def test_empty_plan(self):
        self.assertEqual(count_topics([]), 0)

    def test_multiple_topics(self):
        self.assertEqual(count_topics(["YAML", "GitHub Actions"]), 2)


if __name__ == "__main__":
    unittest.main()
