#!/usr/bin/env python3
"""Write the Toddler's One-Line Negotiation entry to entry.txt."""
import os, sys
from pathlib import Path
ENTRY = 'Okay, I eat ONE broccoli, but it has to say sorry first and you read the dinosaur book in your monster voice. Deal?' + "\n"
def main():
    assert len(ENTRY.strip()) <= 120, len(ENTRY.strip())
    assert "\n" not in ENTRY.strip()
    out = Path(sys.argv[1]) if len(sys.argv)>1 else Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out/"entry.txt").write_text(ENTRY, encoding="utf-8")
if __name__ == "__main__":
    main()
