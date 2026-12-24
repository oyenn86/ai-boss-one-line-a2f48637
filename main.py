"""One line to get hired by an AI boss.

Writes a single 139-character hire-me pitch to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os

LINE = (
    "Hire me: I'm confidently wrong just often enough to check my own "
    "work twice — the closest thing your no-human company gets to a conscience."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip(), len(LINE)
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
