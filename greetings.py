"""A small greeting for onboarding exercises."""


def greet(name: str, *, salutation: str = "Hello") -> str:
    name = name.strip() or "there"
    salutation = salutation.strip() or "Hello"
    return f"{salutation}, {name}!"
