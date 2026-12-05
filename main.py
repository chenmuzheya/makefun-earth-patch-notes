"""make.fun entry: Planet Earth v2.0 Patch Notes.

Writes a single patch-notes line to /output/entry.txt and verifies
the written bytes match the intended line exactly.
"""

LINE = (
    "v2.0: Fixed bug where Mondays arrived before the weekend had "
    "finished loading; known issue \u2014 humans still have not read "
    "the manual."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280


def main() -> None:
    if len(LINE) > MAX_LENGTH:
        raise ValueError(
            f"Entry line is {len(LINE)} characters, over the {MAX_LENGTH} limit."
        )
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Byte-for-byte verification read-back.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("Verification failed: written bytes differ from LINE.")


if __name__ == "__main__":
    main()
