#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun one-liner entry.

Writes a single voicemail greeting, recorded by a cat named Miso, to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Python 3.13, standard library only, no network, deterministic.
"""

import hashlib
import os
import sys

# --- The greeting, composed from named parts -----------------------------

CAT_NAME = "Miso"

# Opening: a real voicemail greeting, spoken by the cat herself.
OPENING = f"Hi, it's {CAT_NAME}."

# The cat-specific detail: asleep on the keyboard, the classic cat nap spot.
NAP = "I'm asleep on your keyboard."

# The voicemail instruction, as every greeting needs one.
INSTRUCTION = "Leave a message"

# The punch: a deadpan twist, delivered as a one-word stinger in the
# last word of the greeting. Cats do not ignore you quietly — they
# ignore you loudly, at 4 a.m., demanding food. Ending on "Loudly."
# puts the paradox last, where a spoken punch belongs.
PUNCH = "I'll ignore it at 4 a.m."

STINGER = "Loudly."

LINE = f"{OPENING} {NAP} {INSTRUCTION}. {PUNCH} {STINGER}"


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 120:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
