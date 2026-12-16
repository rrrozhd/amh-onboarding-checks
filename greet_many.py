from collections.abc import Iterable

from greetings import greet


def greet_many(names: Iterable[str]) -> list[str]:
    """Greet nonblank names in input order, keeping duplicates."""
    greetings = []
    for name in names:
        name = name.strip()
        if name:
            greetings.append(greet(name))
    return greetings
