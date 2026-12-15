#!/usr/bin/env python3
"""Entry generator: One Line, Real Pain -- Friday deploys.

Deploying late on a Friday is a rite of passage every
engineer regrets.  The entry reframes the 4:55 p.m. deploy
not as bravery but as booking your weekend in the emergency
Slack channel.  The specific time matters: 4:55 is close
enough to quitting time that everyone who could help is
already mentally gone.

Limit is 140 characters; the entry is 102.  Validation
runs before the file write, and the destination defaults
to /output with a MAKEFUN_OUTPUT_DIR override so the
script can be exercised locally.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 140

ENTRY_STRING = (
    "Deploying Friday 4:55 p.m. isn't bravery; it's scheduling "
    "your weekend in the emergency Slack channel."
)


def validate(entry: str) -> None:
    """Fail fast on blank, long, or multi-line text."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
