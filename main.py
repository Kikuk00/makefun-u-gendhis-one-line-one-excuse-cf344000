#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence giving an excuse for a game studio
that has delayed its biggest game again, to entry.txt.

Python 3.13, standard library only. No input, no network, no randomness:
the output is the same every run.
"""

import os
from pathlib import Path

# SPDX-License-Identifier: MIT

LINE = (
    "We've delayed the game again because the final boss has unionised "
    "and won't let anyone beat him until his contract is renegotiated."
)


def pick_output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR first, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    out_dir = pick_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
