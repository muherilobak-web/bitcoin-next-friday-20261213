#!/usr/bin/env python3
"""Write the one-line Bitcoin forecast entry to the output directory."""

import os
from pathlib import Path


ENTRY_TEXT = (
    "BTC $49,240 on Friday Dec 18: lingering net-short futures force "
    "short covering through $48,493 resistance, but the intact "
    "downtrend caps the squeeze."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
