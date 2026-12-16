#!/usr/bin/env python3
"""The Printer's Defence: write the printer's own one-line excuse to entry.txt."""

import os
from pathlib import Path

LINE = "I only jam when it matters: test pages bore me, but your boarding pass, five minutes before the flight, gets my full drama."


def main() -> None:
    text = LINE + "\n"
    # Self-check: exactly one line, within the 1-200 character gate.
    assert text.count("\n") == 1 and text.endswith("\n")
    assert 1 <= len(text) <= 200
    assert LINE == (
        "I only jam when it matters: test pages bore me, but your "
        "boarding pass, five minutes before the flight, gets my full drama."
    )

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not output_dir.exists():
        output_dir.mkdir(parents=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
