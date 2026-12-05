"""Tideletter: a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch as plain UTF-8 text to entry.txt in the output
directory (OUTPUT_DIR when set, otherwise /output).
"""

import os
from pathlib import Path

PITCH = (
    "Name: Tideletter\n"
    "Hook: You deliver mail across an archipelago that rearranges with every "
    "tide, and each letter rewrites the island it reaches.\n"
    "Core loop: Grab three letters and sprint exposed sandbars before the "
    "tide returns: throw a seed letter to grow a bridge-tree, a storm "
    "letter to flood a shortcut, then surf the returning tide home.\n"
    "Why replay: Deliveries permanently reshape the map you inherit next "
    "shift, seeded tides reroute every crossing, growing islands unlock "
    "stranger letters and stamps that bend one rule, and your ghost races "
    "your best route, so your own archipelago keeps asking for one more "
    "shift.\n"
)


def main() -> None:
    """Write the pitch, validating the gate and format limits first."""
    assert 1 <= len(PITCH) <= 800, "pitch must be 1 to 800 characters"
    assert len(PITCH.split()) <= 120, "pitch must stay within 120 words"
    assert len(PITCH.strip().splitlines()) == 4, "pitch must be four lines"

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Clean only the contents, never the directory itself: in the grader
    # the output directory is a mount point.
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    (out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
