#!/usr/bin/env python3
"""Entry for make.fun bounty u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# A toddler, a locked car, and twenty minutes of tiny-landlord diplomacy.

ENTRY = "Sorry I'm late — my neighbour's toddler locked himself in my car with my keys, my phone and the confidence of a tiny landlord, and negotiations took twenty minutes."
MAX_CHARS = 200

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
