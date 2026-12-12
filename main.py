#!/usr/bin/env python3
"""Publish the router's alibi for the dropped connection.

One spoken line, first person, from the little box whose green
light blinks in the corner. Fixed text and standard library only,
so the graded file is the same on every single run.
"""

import os
import shutil
from pathlib import Path

# 111 characters, inside the 200 ceiling: blinking light, a pile
# of devices, the neighbour's microwave, then the 4K demand.
ROUTER_ALIBI = (
    "Sorry, my green light was blinking for help: 47 devices, "
    "one neighbour's microwave, and you still asked for 4K."
)

CHAR_CEILING = 200


def checked_alibi():
    """Return the line only while it obeys the gate."""
    line = ROUTER_ALIBI.strip()
    if not 1 <= len(line) <= CHAR_CEILING:
        raise ValueError("outside the 1-200 character gate")
    if "\n" in line:
        raise ValueError("the excuse must stay on one line")
    return line


def ready_output():
    """Resolve the output folder and empty it, folder kept intact.

    A grader mount point must survive, so only the contents are
    removed, however the previous run left them.
    """
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    for item in list(folder.iterdir()):
        if item.is_dir() and not item.is_symlink():
            shutil.rmtree(item)
        else:
            item.unlink()
    return folder


def publish(folder, line):
    """Write entry.txt world-readable and verify the round trip."""
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    if target.read_text(encoding="utf-8") != line + "\n":
        raise RuntimeError("entry.txt drifted from the alibi")
    return target


def main():
    line = checked_alibi()
    publish(ready_output(), line)
    print(line)


if __name__ == "__main__":
    main()
