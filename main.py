"""The Pillow's Alibi: one funny line, written deterministically."""

import os

LINE = (
    "Your Honor, he whispered at 3 a.m. he was quitting his job, "
    "so I kept his head down and enforced his resignation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
