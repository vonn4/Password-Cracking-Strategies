import itertools
import unittest
from password_strategy_lab.strategies import dictionary, mixed

class StrategyTests(unittest.TestCase):
    def test_mixed(self):
        self.assertEqual(list(itertools.islice(mixed.generate_candidates(["cat"], 1), 3)),
                         ["cat0", "cat1", "cat2"])

    def test_mixed_validation(self):
        with self.assertRaises(ValueError):
            list(mixed.generate_candidates(["cat"], 6))

    def test_two_word(self):
        self.assertEqual(list(dictionary.generate_two_word_candidates(["cat", "dog"])),
                         ["catcat", "catdog", "dogcat", "dogdog"])

    def test_three_word(self):
        self.assertEqual(list(dictionary.generate_three_word_candidates(["cat"])), ["catcatcat"])

    def test_length_pruning(self):
        self.assertEqual(list(dictionary.generate_two_word_candidates(["x" * 15, "cat"])),
                         ["x" * 15 + "cat", "cat" + "x" * 15, "catcat"])
