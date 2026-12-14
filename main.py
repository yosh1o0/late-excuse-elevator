"""A single-sentence excuse for being late, elevator edition."""

import os

EXCUSE = (
    "The elevator stopped on every floor like it was collecting gossip, "
    "and I was too well-raised to interrupt a building mid-story."
)


def main() -> None:
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
