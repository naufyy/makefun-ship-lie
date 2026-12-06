"""The Friday Ship Lie-Off: the most convincing lie a developer tells
themselves right before shipping on a Friday. Writes the line to
/output/entry.txt."""

import os

TEXT = (
    "Nobody uses this feature on weekends. By Monday I will have "
    "forgotten I shipped it, which is the same as it never happening."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
