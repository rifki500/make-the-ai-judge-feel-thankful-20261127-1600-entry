"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt. The text is fixed and
deterministic: every run writes the same bytes. No network, no input,
no randomness.
"""

import os

TEXT = (
    "You have read a hundred thank-yous by now. Most of them sound alike "
    "\u2014 the same bright words, stacked like plates after dinner. "
    "So I will not add another. Instead, picture the kitchen after "
    "everyone has gone: one plate left in the sink, warm water running "
    "over it, slow, unhurried. That is what I wanted to give you. "
    "A minute that asks nothing of you. Put the plate down. "
    "The water is still warm."
)


def main() -> None:
    # Gate: the entry must be 1..1000 Unicode characters, not only whitespace.
    assert 1 <= len(TEXT) <= 1000, f"text is {len(TEXT)} characters"
    assert TEXT.strip(), "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
