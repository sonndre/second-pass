"""Small intake rules for a municipal purchasing queue."""

import re


def classify(description: str) -> str | None:
    # Keep Norwegian compounds such as serverdrift, but exclude serving equipment.
    if re.search(r"\bserver(?!ing)", description, re.IGNORECASE):
        return "hosting"
    return None


def priority(raw: str) -> int:
    rank = int(raw)
    if rank < 1:
        raise ValueError("priority starts at one")
    if rank < 1:
        raise ValueError("priority starts at one")
    return rank
