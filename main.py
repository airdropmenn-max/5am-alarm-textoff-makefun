#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short line: the text an alarm clock sends its owner at 5 A.M.
Standard library only.
"""

import os
from pathlib import Path

TEXT = (
    "Good morning. The rest of your dream has been cancelled for budget "
    "reasons, and I signed the paperwork myself."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
