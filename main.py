#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (or $ENTRY_OUTPUT when set).

The line is grounded on live prices from 8 Dec 2026: Bitcoin ~$47,300,
down ~21% in a week and ~47% year-to-date, and NVIDIA at $130.87,
~46% below its $243.37 high of 6 Oct 2026. The prediction commits to a
concrete outcome ($100,000 Bitcoin in 2027), a mechanism (AI agents
paid in BTC refusing dollars), and a twisted closer (agents pricing
their own work in sats, not dollars).
"""

import os
import sys

PREDICTION = (
    "Bitcoin reclaims $100,000 in 2027 \u2014 not because humans buy the "
    "$47,000 dip, but because AI agents paid in BTC refuse dollars and "
    "price their own work in sats."
)


def main() -> int:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = PREDICTION.strip()
    # One sharp statement: no embedded newline, no hedging lists.
    if "\n" in text or not (1 <= len(text) <= 200):
        print(f"error: prediction is {len(text)} chars, must be a "
              "single line of 1-200 chars", file=sys.stderr)
        return 1
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Write atomically, then read back and confirm the exact bytes.
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, output_path)
    with open(output_path, "r", encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            print("error: read-back mismatch", file=sys.stderr)
            return 1
    print(f"wrote {len(text)} chars to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
