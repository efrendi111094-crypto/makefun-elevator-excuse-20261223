"""Write one first-person elevator excuse to /output/entry.txt."""

import os

# Revised line: the victim he shut out makes the grudge petty and specific,
# and the punishment he was dodging becomes the late punchline.
EXCUSE = (
    "I stopped between 7 and 8 at 8:47 because the man from 9 hit "
    "CLOSE DOOR 14 times on a woman running with coffee, so I gave "
    "him the wait he tried to skip."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert "\n" not in text, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
