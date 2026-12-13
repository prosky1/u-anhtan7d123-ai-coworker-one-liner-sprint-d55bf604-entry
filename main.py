"""AI Coworker One-Liner Sprint entry.

Writes the single one-liner to /output/entry.txt as UTF-8.
The gate accepts 1 to 120 characters, not only white space.
"""

import os

LINE = (
    "At my 9:04 review, my AI coworker quoted my 2 a.m. "
    "'just ship it' to HR; now I ask its permission to log off."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
