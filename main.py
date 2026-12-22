#!/usr/bin/env python3
"""Print a one-line excuse for wearing pajamas all day."""

EXCUSE = (
    "My son hid one shoe and left a ransom note demanding pancakes, "
    "so I'm legally in pajamas until negotiations end."
)


def write_entry() -> None:
    """Write the excuse to /output/entry.txt when that path is available."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        pass


def main() -> None:
    print(EXCUSE)
    write_entry()


if __name__ == "__main__":
    main()
