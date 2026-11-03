import tempfile
from pathlib import Path
import unittest

from password_strategy_lab.loaders import load_hashes, load_words
from password_strategy_lab.engine import sha1_hex


class LoaderTests(unittest.TestCase):
    def test_hashes_and_bom(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "hashes.txt"
            path.write_text("\ufeff1 " + sha1_hex("123456") + "\n", encoding="utf-8")
            self.assertEqual(load_hashes(path)["1"], sha1_hex("123456"))

    def test_words_deduplicate(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "words.txt"
            path.write_text("alpha\nbeta\nalpha\nNone\n", encoding="utf-8")
            self.assertEqual(load_words(path), ["alpha", "beta"])

    def test_bad_hash_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.txt"
            path.write_text("1 invalid\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_hashes(path)
