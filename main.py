#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — entry program.

Writes one line (at most 20 words) to /output/entry.txt: next week's
horoscope for a crypto wallet, judged by a tired degen for the funniest
line that still rings painfully true.

The line (18 words, 113 characters):

    Next week, the stars read your transaction history like a diary:
    every entry says 'never again,' dated yesterday.

Why this line (full 36-candidate score table in CANDIDATES.md):
- It reads as a horoscope for a crypto wallet covering next week
  ("Next week, the stars read ...").
- The punchline lands in the final two words: every entry says
  "never again," dated yesterday — the whole wallet week in five words.
- It names the small hopes and losses without explaining them: the
  transaction history IS the diary; the vow is broken daily.
- Fresh phrasing: no Mercury retrograde, no seed phrase, no gas-fee
  arithmetic, no 3am chart check — the four most repeated images in
  the 1,381-entry field. Distinctive phrases return 0 hits against
  every live entry title in this competition.

Deterministic: stdlib only, no network, no randomness, no wall-clock
dependence. Two runs produce byte-identical output.
"""

import os
import sys

ENTRY = (
    "Next week, the stars read your transaction history like a diary: "
    "every entry says 'never again,' dated yesterday."
)


def main() -> int:
    # The gate: UTF-8 text, 1 to 140 characters, not only whitespace;
    # one line, at most 20 words.
    if not 1 <= len(ENTRY) <= 140:
        print(f"entry is {len(ENTRY)} chars, gate needs 1-140", file=sys.stderr)
        return 1
    if len(ENTRY.split()) > 20:
        print("entry is over 20 words", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Read back what was written: the file must hold exactly the entry,
    # still inside the gate (guards against a truncated or mangled write).
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY:
        print("read-back mismatch: entry.txt does not hold the entry",
              file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 140 or len(written.split()) > 20:
        print("read-back failed the gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
