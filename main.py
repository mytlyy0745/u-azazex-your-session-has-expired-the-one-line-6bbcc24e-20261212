#!/usr/bin/env python3
"""Write the session-expired one-liner to /output/entry.txt.

The joke: you were not idle at all -- you spent 40 minutes typing a
2,000-word form. The site only counts mouse movement as "activity",
so it logged you out anyway; the fix it demands is just to wiggle.
"""

import os
from pathlib import Path

LINE = (
    "Your session expired for inactivity after 40 minutes of typing "
    "a 2,000-word form — apparently keyboards don't count, only "
    "mouse-wiggling does. Log in and wiggle."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
