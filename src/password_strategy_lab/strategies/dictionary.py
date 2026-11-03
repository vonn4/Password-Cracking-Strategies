"""Dictionary baseline and multiword scaffolds for Cerilo's workstream."""
from collections.abc import Iterable, Iterator


def generate_candidates(words: Iterable[str]) -> Iterator[str]:
    for word in words:
        if 3 <= len(word) <= 20:
            yield word


def generate_two_word_candidates(words: Iterable[str]) -> Iterator[str]:
    """TODO: length-aware two-word generation."""
    raise NotImplementedError("Assigned to dictionary strategy workstream")


def generate_three_word_candidates(words: Iterable[str]) -> Iterator[str]:
    """TODO: prioritized, length-aware three-word generation."""
    raise NotImplementedError("Assigned to dictionary strategy workstream")
