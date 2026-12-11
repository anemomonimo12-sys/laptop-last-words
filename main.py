"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

LINE = "1%, screen flickering out my will in Morse: Chrome gets nothing, my fan gets therapy."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
