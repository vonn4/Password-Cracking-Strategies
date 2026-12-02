"""Lazy dictionary-word plus numeric-suffix generation."""
from collections.abc import Iterable, Iterator

def generate_candidates(words: Iterable[str], max_suffix_digits: int = 3) -> Iterator[str]:
    if not 1 <= max_suffix_digits <= 5:
        raise ValueError("max_suffix_digits must be 1..5")
    valid = [word for word in words if word.isascii() and word.isalpha() and word.islower()]
    for digit_count in range(1, max_suffix_digits + 1):
        for word in valid:
            if 3 <= len(word) + digit_count <= 20:
                for number in range(10 ** digit_count):
                    yield word + f"{number:0{digit_count}d}"
