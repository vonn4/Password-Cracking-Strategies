"""Shared offline SHA-1 digest matcher and performance metrics."""
from collections.abc import Iterable
from dataclasses import dataclass, field
import hashlib
import time


def sha1_hex(candidate: str) -> str:
    return hashlib.sha1(candidate.encode("ascii")).hexdigest()


@dataclass
class Experiment:
    strategy: str
    attempts: int = 0
    seconds: float = 0.0
    matches: dict[str, str] = field(default_factory=dict)
    exhausted: bool = False

    @property
    def candidates_per_second(self) -> float:
        return self.attempts / self.seconds if self.seconds else 0.0


def run_experiment(
    targets: dict[str, str],
    candidates: Iterable[str],
    *,
    strategy: str,
    max_candidates: int | None = None,
) -> Experiment:
    if max_candidates is not None and max_candidates < 1:
        raise ValueError("max_candidates must be positive")
    result = Experiment(strategy=strategy)
    remaining: dict[str, list[str]] = {}
    for uid, digest in targets.items():
        remaining.setdefault(digest, []).append(uid)
    # Keep duplicate tracking bounded during multi-million-candidate searches.\n    seen: set[str] = set()\n    max_seen = 250_000
    start = time.perf_counter()
    try:
        for candidate in candidates:
            if not remaining:
                result.exhausted = True
                break
            if max_candidates is not None and result.attempts >= max_candidates:
                break
            if not (3 <= len(candidate) <= 20):
                continue
            if not candidate.isascii() or not candidate.isalnum() or candidate.lower() != candidate:
                continue
            if candidate in seen:
                continue
            if len(seen) < max_seen:\n                seen.add(candidate)
            result.attempts += 1
            digest = sha1_hex(candidate)
            for uid in remaining.pop(digest, []):
                result.matches[uid] = candidate
        else:
            result.exhausted = True
    finally:
        result.seconds = time.perf_counter() - start
    return result
