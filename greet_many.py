from typing import Iterable, List

from greetings import greet


def greet_many(names: Iterable[str]) -> List[str]:
    """Greet each nonblank name in input order, including repeats."""
    greetings = []
    for name in names:
        name = name.strip()
        if name:
            greetings.append(greet(name))
    return greetings
