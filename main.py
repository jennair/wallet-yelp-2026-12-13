"""Entry for the make.fun bounty: Your Wallet's One-Line Yelp Review of Your Spending.

Writes the wallet's two-star review of its owner's spending (160 of
the 199 characters allowed) to $OUTPUT_DIR/entry.txt (default
/output/entry.txt).
"""

import os

# The forgotten $11.99 meditation subscription and the 2 a.m. energy
# drinks reverse each other: calm bought monthly, stress bought nightly.
TEXT = "★★☆☆☆ He pays $11.99 a month for a meditation app he last opened in March, then buys energy drinks at 2 a.m. to recover from the stress of checking his balance."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
