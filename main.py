#!/usr/bin/env python3
"""Write the session-expired one-liner to /output/entry.txt.

The joke: you were not idle at all -- you were typing for 40 minutes.
The site only counts mouse movement as "activity", so it logged you
out for inactivity anyway, and now wants you to perform activity.
"""

import os
from pathlib import Path

LINE = (
    "Your session expired for inactivity after 40 minutes of typing "
    "— apparently keyboards don't count, only mouse-wiggling does. "
    "Log in again and perform activity."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
