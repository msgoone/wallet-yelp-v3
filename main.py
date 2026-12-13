"""Wallet Yelp review V3: one line, written to /output/entry.txt."""

import os

REVIEW = (
    "★★☆☆☆ For 11 years I guarded every card he owned; now his phone "
    "pays in 2 seconds and I only come out for a 40-cent loyalty stamp."
)


def main() -> None:
    # Gate: one line, 1-199 characters, UTF-8.
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
