#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""What Your Smart Fridge Judges You For at 2 AM — make.fun entry.

Writes one funny English sentence (at most 180 characters): the
message a smart fridge sends to the family group chat after the
fourth 2 AM door opening. Standard library only.
"""

import os
from pathlib import Path

# Winner of a 10-candidate blind order-swapped duel (see
# CANDIDATES.md): premise in the first words, cold-glow specificity,
# and the respawn-the-cake twist saved for the final beat.
ENTRY = (
    "Family chat — fourth 2 AM opening: I'm a fridge, not a slot "
    "machine; staring in my cold glow won't respawn the cake you "
    "ate at midnight."
)
MAX_CHARS = 180
REQUIRED = ("fourth", "2 AM", "fridge", "cold glow", "respawn",
            "midnight")


def validate(text: str) -> None:
    """Enforce the gate: one trimmed sentence inside the cap."""
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    missing = [part for part in REQUIRED if part not in text]
    if missing:
        raise ValueError(f"line missing premise parts: {missing}")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != ENTRY:
        raise RuntimeError("round-trip mismatch")
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {target}")


if __name__ == "__main__":
    main()
