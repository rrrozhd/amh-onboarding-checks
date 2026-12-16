"""A small greeting for onboarding exercises."""

DEFAULT_SALUTATION = "Hello"
DEFAULT_NAME = "there"


def greet(name: str, *, salutation: str = DEFAULT_SALUTATION) -> str:
    """Return "<salutation>, <name>!".

    Surrounding whitespace is stripped from both parts. A blank salutation
    falls back to "Hello" and a blank name falls back to "there".
    """
    salutation = salutation.strip() or DEFAULT_SALUTATION
    name = name.strip() or DEFAULT_NAME
    return f"{salutation}, {name}!"
