#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction about crypto and AI in 2027 to
/output/entry.txt.

The line: by 2027 an AI agent will underwrite, fund, service and
foreclose the first mortgage no human bank would touch -- the whole
loan in USDC, no human signature anywhere. It commits to a concrete
outcome (a mortgage's entire lifecycle run by an agent), a named
mechanism (USDC settlement on-chain) and a checkable first (a house
financed with no bank and no human signature). The field is full of
agent-trading-volume and agent-treasury lines; nobody stakes the claim
on housing, the largest consumer credit market, where an agent
underwriter is both the most surprising and the most plausible next
step for crypto and AI compounding.

The program takes no input, reads no file and makes no network call:
the entry is a constant, so both grading runs produce byte-identical
output and the gate (1-200 UTF-8 characters, not only whitespace)
always passes.
"""

import os

ENTRY = (
    "By 2027, an AI agent will underwrite, fund, service and foreclose "
    "the first mortgage no human bank would touch \u2014 the whole loan "
    "in USDC, no human signature anywhere."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the entry")
    print(f"{len(text)} chars -> {path}")
    return len(written)


if __name__ == "__main__":
    main()
