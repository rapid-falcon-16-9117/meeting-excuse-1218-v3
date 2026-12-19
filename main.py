#!/usr/bin/env python3
"""Emit the one-sentence meeting excuse entry for this bounty."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I spent 22 minutes volunteering for Finance's roadmap "
    "before Marcus asked why his team had adopted me."
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_limits() -> None:
    words = EXCUSE.split()
    assert 1 <= len(EXCUSE) <= 150, f"entry is {len(EXCUSE)} chars, gate is 1-150"
    assert len(words) <= 20, f"entry is {len(words)} words, limit is 20"
    assert EXCUSE.count(".") == 1 and EXCUSE.endswith("."), "entry must be one sentence"


def main() -> None:
    check_limits()
    target = output_path()
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
