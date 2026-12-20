"""Out-of-office auto-reply entry.

Writes a single funny auto-reply line to /output/entry.txt.
Deterministic, standard library only, no input and no network.
"""

import os


LINE = (
    "Out of office, so this email has been promoted to 'not my problem.' "
    "Congratulations to everyone involved — especially me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
