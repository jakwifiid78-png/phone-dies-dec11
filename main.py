"""Phone dies at 1%: one-line joke (max 140 characters)."""

import os

# Final entry text.
LINE = (
    "At 1%, my phone spends its last breath warning me it's dying "
    "— thanks, that's exactly the energy I needed you to save."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
