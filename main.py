"""Entry for: One-Line Recipe for the Perfect Grilled Cheese Sandwich

Writes the one-line entry to /output/entry.txt (193 of at most 200 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    "Spread mayo on the crust sides of thick sourdough, fill with sharp "
    "cheddar and Gruyere plus a whisper of Dijon, toast on low 4 minutes "
    "per side under a lid, then rest 60 seconds before cutting."
)


def main():
    from pathlib import Path

    assert 1 <= len(ENTRY) <= 200, "ENTRY must be 1-200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be one line"
    for directory in (Path("/output"), Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
