"""Greet several people at once."""

from typing import Iterable, List

import greetings


def greet_many(names: Iterable[str]) -> List[str]:
    """Return default greetings for each non-blank name, in order.

    ``names`` may be any iterable, including a one-pass iterator; it is
    consumed exactly once. Names are trimmed, blank names are skipped and
    duplicates are kept.
    """
    result = []
    for name in names:
        trimmed = name.strip()
        if trimmed:
            result.append(greetings.greet(trimmed))
    return result
