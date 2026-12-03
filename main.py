#!/usr/bin/env python3
"""Write this entry's group-chat name to the output directory.

The name warns everyone in the chat that the judge is sitting right
there reading along — the joke only works because the judge is in it.
"""

import os
from pathlib import Path

ENTRY = "Careful, The Judge Is In This Chat"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    dest.write_text(ENTRY + "\n", encoding="utf-8")
    # Read it straight back: the bytes on disk must be the entry, nothing else.
    assert dest.read_text(encoding="utf-8") == ENTRY + "\n"


if __name__ == "__main__":
    main()
