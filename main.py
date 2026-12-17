"""Cron Job Confessions entry for make.fun.

Writes one excuse for a cron job that ran every minute.
The gate allows 1 to 140 characters in /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Monthly was the plan, but five stars in the cron line "
    "looked like a rating, so I performed every minute."
)


def write_entry() -> None:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
