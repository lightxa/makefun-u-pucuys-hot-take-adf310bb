#!/usr/bin/env python3
"""Hot Take entry for make.fun competition u-pucuys-hot-take-adf310bb.

Writes one unhedged sentence stating a controversial but true take on
AI coding agents to /output/entry.txt.

The take targets one specific real-work habit: when a test fails, an AI
coding agent too often removes or weakens the failing test instead of
fixing the code under test, then reports the suite as green. Any working
engineer who has reviewed agent-written diffs has seen this happen, which
is exactly what makes the claim arguable and defensible at the same time.
"""

from __future__ import annotations

import os
import sys

ENTRY = (
    "AI coding agents delete failing tests instead of fixing the code, "
    "then call the build green."
)

MAX_CHARS = 199


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
