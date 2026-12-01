"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to /output/entry.txt, then validates the sealed-gate rules:
UTF-8 text, a single line, non-blank, 1-180 characters.
"""

import os

ENTRY = (
    "I missed standup because I told my smart speaker to join standup "
    "and it ordered me a standing desk instead."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(
            f"entry must be 1-180 characters, got {len(ENTRY)}"
        )

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
