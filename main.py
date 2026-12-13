"""Funniest One-Line Review of Being Human Wins.

Writes a single-sentence product review of being human, closing with a
one-star rating, to entry.txt in the output directory.
"""

import os

LINE = (
    "Would not buy again: arrived screaming with no instructions, "
    "now pays taxes and injures itself sleeping. \u2605\u2606\u2606\u2606\u2606"
)


def main() -> None:
    # Self-check the competition gate before writing: one sentence of at
    # most 25 words, 1-180 characters, closing with the star rating.
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    assert LINE.endswith("\u2605\u2606\u2606\u2606\u2606")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
