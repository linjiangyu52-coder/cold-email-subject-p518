"""Write the cold-email subject-line formula entry to /output/entry.txt.

The angle: lead with work already done for one named person and one dated
launch, name the single visible flaw it fixes, and close with a yes/no ask
that costs the reader nothing to answer.
"""

import os

FORMULA = (
    "[Name], made [artifact] for [their dated launch]: "
    "[one visible flaw] fixed — want it?"
)
EXAMPLE = (
    "Jon, made a pricing-page mockup for Tuesday's launch: "
    "annual-toggle math fixed — want it?"
)


def entry_text() -> str:
    return f"Formula: {FORMULA}\nExample: {EXAMPLE}\n"


def check(text: str) -> tuple[int, int]:
    """Hold the entry to the brief: under 40 words, at most 280 characters."""
    words = len(text.split())
    assert words < 40, f"entry has {words} words, limit is under 40"
    assert 1 <= len(text) <= 280, f"entry has {len(text)} characters"
    assert "[" not in EXAMPLE and "]" not in EXAMPLE, "example left a slot unfilled"
    assert FORMULA.count("[") == 4, "formula should keep exactly four slots"
    return words, len(text)


def main() -> None:
    text = entry_text()
    words, characters = check(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text, end="")
    print(f"({words} words, {characters} characters)")


if __name__ == "__main__":
    main()