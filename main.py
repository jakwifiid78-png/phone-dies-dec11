"""One-line joke entry about a phone at one percent."""

import os

# The last-percent punchline.
ENTRY = "At 1%, my phone spends its last breath warning me it's dying — thanks, that's exactly the energy I needed you to save."


def write_output():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_output()
