#!/usr/bin/env python3
"""Write one line of advice for a fresh start.

The line works because starting over rarely fails on ambition; it stalls
on the first ordinary morning. Preparing coffee and shoes the night
before turns tomorrow's first step into something already set up, so
the person beginning again meets a small kindness from their past self
instead of another decision to make while motivation is still waking up.
"""

import os
from pathlib import Path


LINE = (
    "Tonight, leave coffee ready and shoes by the door; "
    "a beginning goes easier when help is already waiting."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
