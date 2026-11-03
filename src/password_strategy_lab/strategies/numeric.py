"""Bounded numeric baseline; extended strategies are Peter's workstream."""
from collections.abc import Iterator


def generate_candidates(max_digits: int = 4) -> Iterator[str]:
    if not 3 <= max_digits <= 10:
        raise ValueError("max_digits must be between 3 and 10")
    for length in range(3, max_digits + 1):
        for value in range(10 ** length):
            yield f"{value:0{length}d}"
