#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline."""

from pathlib import Path

EXCUSE = (
    "Sorry — I spent Tuesday making the spreadsheet look finished "
    "instead of finishing it, and by Wednesday I believed my own formatting."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the sandbox.
        Path("entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
