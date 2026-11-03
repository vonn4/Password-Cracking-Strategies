"""Input validation for instructor-provided hashes and dictionary."""
from pathlib import Path
import re
import warnings

SHA1_RE = re.compile(r"[0-9a-f]{40}")
WORD_RE = re.compile(r"[a-z]+")


def load_hashes(path: str | Path) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for line_no, raw in enumerate(Path(path).read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) != 2 or not SHA1_RE.fullmatch(parts[1].lower()):
            raise ValueError(f"Invalid SHA-1 record at line {line_no}")
        user_id, digest = parts
        if user_id in hashes:
            raise ValueError(f"Duplicate user ID at line {line_no}: {user_id}")
        hashes[user_id] = digest.lower()
    if not hashes:
        raise ValueError("No hashes found")
    return hashes


def load_words(path: str | Path) -> list[str]:
    seen: set[str] = set()
    words: list[str] = []
    for raw in Path(path).read_text(encoding="utf-8-sig").splitlines():
        word = raw.strip()
        if not word or word.startswith("#"):
            continue
        if not WORD_RE.fullmatch(word):
            warnings.warn(f"Skipping dictionary entry outside lowercase a-z constraints: {word!r}", stacklevel=2)
            continue
        if word not in seen:
            seen.add(word)
            words.append(word)
    if not words:
        raise ValueError("No dictionary words found")
    return words
