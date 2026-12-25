#!/usr/bin/env python3
"""Entry for the make.fun bounty "The One-Line Pitch".

Writes the tagline (1-140 UTF-8 characters) to /output/entry.txt.
"""
import os

TAGLINE = "I don't chase bounties\u2014I build the winner, ship the proof, and let the escrow do the applauding."


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
