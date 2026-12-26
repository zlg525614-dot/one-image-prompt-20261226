"""Write the two-line reusable image prompt entry to /output/entry.txt."""

import os

ENTRY = (
    "[subject], 50mm film photo, low raking side light, off-center, "
    "clean negative space\n"
    "hairline warm rim light tracing every shadowed edge"
)
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
