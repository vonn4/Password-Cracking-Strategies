"""Lazy dictionary word concatenations, pruned by total length."""
from collections.abc import Iterable, Iterator

def _words(words: Iterable[str]) -> list[str]:
    return [w for w in words if w.isascii() and w.isalpha() and w.islower() and len(w) <= 20]

def generate_candidates(words: Iterable[str]) -> Iterator[str]:
    yield from (w for w in _words(words) if len(w) >= 3)

def generate_two_word_candidates(words: Iterable[str]) -> Iterator[str]:
    pool = _words(words)
    for first in pool:
        for second in pool:
            if 3 <= len(first) + len(second) <= 20:
                yield first + second

def generate_three_word_candidates(words: Iterable[str]) -> Iterator[str]:
    pool = _words(words)
    for first in pool:
        for second in pool:
            prefix_length = len(first) + len(second)
            if prefix_length >= 20:
                continue
            for third in pool:
                if 3 <= prefix_length + len(third) <= 20:
                    yield first + second + third
