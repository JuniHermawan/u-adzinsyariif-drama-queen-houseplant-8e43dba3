"""Drama Queen Houseplant — one dramatic, funny line in the voice of a
houseplant nobody has watered. Deterministic, stdlib only."""

import os

LINE = "You bought me to bring life to the room, then stood there watching me die in it. I have notes. I have a lawyer. I have no water."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
