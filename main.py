#!/usr/bin/env python3
"""Write the Left on Read one-sentence excuse to entry.txt.

Default output is /output/entry.txt as required by the gate.
Set ENTRY_OUTPUT_DIR to a local directory for testing.
"""

import os
from pathlib import Path

ENTRY = (
    "At 10:03 my smartwatch read your text aloud in a meeting, "
    "so I spent the day pretending you were a client named Greg."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
