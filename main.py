#!/usr/bin/env python3
# Toddler negotiation entry: emit the negotiated line for the harness.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "Okay, I eat ONE broccoli, but it has to say sorry first "
    "and you read the dinosaur book in your monster voice. Deal?"
)
MAX_CHARS = 120  # brief cap, verified before writing


def emit() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"too long: {len(LINE)}")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
