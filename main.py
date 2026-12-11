"""One dog, one human, one Yelp review.

The cheese stays locked away, the toast crust does not,
and the lease, somehow, keeps getting renewed.
"""

import os
from pathlib import Path

REVIEW = (
    "4/5 stars: He locks the good cheese in a fridge I cannot open, "
    "calls my 5 a.m. face-lick 'rude,' then shares his toast crust "
    "and warm lap \u2014 awful landlord, would renew forever."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
