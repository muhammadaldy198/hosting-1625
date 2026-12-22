"""Write the fridge's hosting dating line to the grader output file."""

import os

LINE = (
    "Date him: he restocks for guests, "
    "reheats alone, apologizes to you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert LINE.endswith("you.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
