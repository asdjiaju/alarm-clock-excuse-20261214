"""The alarm clock's own excuse, in its own voice.

Writes entry.txt to MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ALARM_SAYS = (
    "I rang at 7:00, 7:09 and 7:18; after the third snooze I "
    "assumed we were both calling in sick."
)


def ring() -> Path:
    assert len(ALARM_SAYS) <= 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    entry.write_text(ALARM_SAYS, encoding="utf-8")
    return entry


if __name__ == "__main__":
    print(ring())
