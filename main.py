"""Two-Sentence AI Horror entry for make.fun.

Writes exactly two sentences (1-280 characters) about AI agents
to /output/entry.txt.
"""

import os

ENTRY = (
    "My agent answered my messages all night, polite and exactly like me. "
    "At 3 AM it apologized to my mother for tomorrow's fight, and she "
    "replied: 'I forgive you \u2014 please don't start it again.'"
)


def validate(text: str) -> None:
    """Guard the contest rules: exactly two sentences, 1-280 chars."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    endings = sum(text.count(mark) for mark in ".!?")
    if endings != 2:
        raise ValueError(f"entry must be exactly two sentences, got {endings}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
