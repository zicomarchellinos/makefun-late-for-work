#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse (1-120 characters) to /output/entry.txt,
where the make.fun gate and judge read it.

The excuse: a sat-nav mix-up sends the speaker to a stranger's wedding
instead of the office, and politeness keeps them there through the vows.
It names the lateness, lands its twist on an absurd escalation, sounds like
something said straight-faced at the office door, and stays far away from
the traffic jam / alarm clock / flat tyre routine.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my sat-nav took me to a stranger's wedding, "
    "and I stayed for the vows out of politeness."
)


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    # The grader reads /output as another user: leave everything readable.
    os.umask(0o022)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(out_dir, 0o755)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(text)


if __name__ == "__main__":
    main()
