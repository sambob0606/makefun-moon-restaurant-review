#!/usr/bin/env python3
"""Write the one-sentence Moon restaurant review for grading."""

from pathlib import Path


REVIEW = (
    "Dinner on the Moon brought a silent Earthrise, soup tethered against "
    "the low gravity, and a regolith tasting menu billed by the "
    "breath—worth returning for the view, not for another two-star meal."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 240:
        raise ValueError("review must contain 1 to 240 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
