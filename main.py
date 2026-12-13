# SPDX-License-Identifier: MIT
"""One-line excuse for being late, for make.fun.

Writes the excuse to /output/entry.txt when that directory exists
(the grader's sandbox), otherwise to ./entry.txt for local runs.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
Judge brief: one line, one joke you get in two seconds — specific,
absurd, deadpan, and short.
"""

import os

EXCUSE = (
    "Sorry I'm late — a mime trapped me in his invisible box, then "
    "wouldn't stop talking about his divorce."
)


def main() -> None:
    text = EXCUSE.strip()
    # Gate checks, exactly as the sealed scorer states them.
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars, need 1..200"
    assert text.strip(), "gate: text is only white space"
    text.encode("utf-8")  # gate: must be valid UTF-8
    # Judge-brief checks: a single line, no list, no paragraph.
    assert "\n" not in text, "brief: more than one line"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars, {len(text.split())} words")


if __name__ == "__main__":
    main()
