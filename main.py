#!/usr/bin/env python3
"""make.fun entry: The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to
/output/entry.txt and self-verifies the gate (1-280 chars, not only
whitespace) before writing. Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "Third load today, love, and I am rinsing your excuses \u2014 "
    "but your favourite hoodie gets the gentle cycle, the good spin, "
    "and my whole drum."
)


def main() -> None:
    text = ENTRY
    # Gate: sealed scorer requires 1-280 chars of non-whitespace UTF-8 text.
    # len() counts characters, matching the scorer's Python len() check.
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"gate failed: entry is {len(text)} chars (need 1-280)")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
