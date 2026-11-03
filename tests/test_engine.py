import unittest
from password_strategy_lab.engine import run_experiment, sha1_hex
from password_strategy_lab.strategies.dictionary import generate_candidates
from password_strategy_lab.strategies.numeric import generate_candidates as numeric_candidates


class EngineTests(unittest.TestCase):
    def test_sha1_known_vector(self):
        self.assertEqual(sha1_hex("abc"), "a9993e364706816aba3e25717850c26c9cd0d89d")

    def test_match_and_duplicate_candidate_skipped(self):
        targets = {"1": sha1_hex("alpha"), "2": sha1_hex("123")}
        r = run_experiment(targets, ["alpha", "alpha", "123"], strategy="test")
        self.assertEqual(r.attempts, 2)
        self.assertEqual(r.matches, {"1": "alpha", "2": "123"})

    def test_dictionary_generation(self):
        self.assertEqual(list(generate_candidates(["a", "apple", "x" * 21])), ["apple"])

    def test_numeric_leading_zeroes(self):
        it = numeric_candidates(max_digits=3)
        self.assertEqual([next(it) for _ in range(3)], ["000", "001", "002"])

    def test_max_candidates(self):
        r = run_experiment({"1": sha1_hex("999")}, numeric_candidates(max_digits=3), strategy="numeric", max_candidates=3)
        self.assertEqual(r.attempts, 3)
        self.assertFalse(r.matches)
