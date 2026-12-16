"""Tiny text-statistics helpers."""

from collections import Counter
import re

_WORD_RE = re.compile(r"[A-Za-z0-9']+")


def _words(text: str) -> list[str]:
    return _WORD_RE.findall(text.lower())


def word_count(text: str) -> int:
    """Return the number of words in *text*."""
    return len(_words(text))


def most_common_word(text: str) -> str | None:
    """Return the most frequent word in *text*, or None if there are no words.

    Ties are broken by whichever tied word appears first in the text.
    """
    words = _words(text)
    if not words:
        return None
    counts = Counter(words)
    best = max(counts.values())
    for word in words:
        if counts[word] == best:
            return word
    return None  # pragma: no cover - unreachable


def reading_time_minutes(text: str, words_per_minute: int = 200) -> float:
    """Estimate reading time in minutes at *words_per_minute*."""
    if words_per_minute <= 0:
        raise ValueError("words_per_minute must be positive")
    return word_count(text) / words_per_minute
