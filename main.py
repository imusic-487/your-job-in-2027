#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one line -- a single-sentence prediction about what AI does to a
specific job by 2027 -- to entry.txt in the output directory.

Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "By 2027, junior lawyers won't draft contracts \u2014 "
    "they'll bill clients for checking whether the AI invented "
    "a case that never existed."
)


def main() -> None:
    # Gate guard: one sentence, 1-140 characters, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert text.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
