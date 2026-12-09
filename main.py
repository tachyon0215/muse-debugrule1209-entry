#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The One-Sentence Debugging Rule": It names the near-universal trap - patching where the error surfaces instead of the unchecked assumption upstream - and hands over a same-day move (log expected vs actual at each step, fix the first divergence) that applies to almost any bug, unlike the narrower flaky-state (A), silent-success (B), environment-drift (C) and race-under-load (E) rules.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = 'Never patch where the error surfaces: log the expected and actual value at each step and fix the first place they diverge, because every fix downstream of that point is only a guess.'
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 200):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
