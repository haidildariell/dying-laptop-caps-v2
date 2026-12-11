"""Last words of a dying laptop, written as a single line.

The caps lock light is still on, so the farewell arrives in
full capitals -- not shouting, just a machine at 1% battery
using its final breath to correct the record.
"""

LINE = "The caps lock light is on. I AM NOT SHOUTING, I'M DYING."

DESTINATIONS = ("/output/entry.txt", "./entry.txt")


def write_line() -> None:
    """Write LINE plus a newline, preferring the grader output path."""
    for destination in DESTINATIONS:
        try:
            with open(destination, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("no writable destination for entry.txt")


def main() -> None:
    write_line()


if __name__ == "__main__":
    main()
