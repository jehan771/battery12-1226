"""Battery at 12 Percent: the funniest one-line excuse.

Writes one line (<=140 characters) to /output/entry.txt and prints it.
Deterministic, standard library only, no network.
"""

LINE = (
    "I didn't die at 12% — I'm a jury of twelve, and we voted "
    "unanimously against your 2 a.m. 'u up?' text to your ex."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
