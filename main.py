#!/usr/bin/env python3
"""Entry 3 for make.fun: The Headline From Crypto's Last Day.

Writes the newspaper headline from crypto's last day, one line, to
/output/entry.txt. Angle: auction listing — the whole market goes under
the hammer, and the buyer pays in the very thing being sold.
"""

import os

HEADLINE = (
    "ENTIRE CRYPTO MARKET SELLS AT AUCTION FOR $12; "
    "BUYER PAYS IN BITCOIN, SO THE SELLER GETS $0"
)


def main() -> None:
    # Gate check, same as the sealed scorer: UTF-8 text, 1-200 chars,
    # one line, not only whitespace.
    assert 1 <= len(HEADLINE) <= 200, "headline outside 1-200 chars"
    assert "\n" not in HEADLINE and HEADLINE.strip(), "headline must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")
    print(HEADLINE)
    print(f"chars: {len(HEADLINE)}")


if __name__ == "__main__":
    main()
