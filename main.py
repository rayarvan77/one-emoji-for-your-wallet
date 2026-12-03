#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the dotted-line face, a wallet so drained it is
barely there anymore, yet still grinding -- to /output/entry.txt and prints it.
"""

import os

ENTRY = "\U0001fae5"


def main() -> None:
    # Gate self-check: exactly one emoji character, nothing else.
    assert len(ENTRY) == 1 and not ENTRY.isspace(), "entry must be exactly one emoji"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
