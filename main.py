#!/usr/bin/env python3
"""Write the one-sentence debugging rule entry."""
import os
from pathlib import Path

LINE = (
    "Never patch where an error surfaces; log expected versus actual "
    "at every step and fix the first place they diverge."
)


def main() -> None:
    # Gate: exactly one sentence on one line, 1-200 characters.
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 1 <= len(LINE) <= 200 and LINE.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
