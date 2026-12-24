"""Write a one-line funny excuse to /output/entry.txt."""

import os

LINE = (
    "I was going to do the dishes, but the sponge gave me the look of a "
    "coworker who has covered my shift three times already, so I "
    "respected its boundaries and walked away."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
