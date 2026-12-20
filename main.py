"""Funniest One-Line Alarm Clock Review.

Writes the single entry line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The gate wants UTF-8
text of 1 to 140 characters, one line.

The review is pinned to this exact clock: its red bedside
glow, its 6:30 shriek, and the battery backup that kept
both alive through a blackout. The five-star verdict
collides with that betrayal, and the last clause turns
the clock's spite into the power source -- one setup,
one turn, no stock Monday gag and no rented-silence
snooze routine.
"""

import os

LINE = (
    "Five stars: during the blackout it glowed red on battery "
    "and screamed at 6:30, proving spite is a renewable "
    "energy source."
)


def main() -> None:
    # Self-check the gate before writing: one line, within the cap.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise SystemExit(f"entry line breaks the gate: {len(LINE)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
