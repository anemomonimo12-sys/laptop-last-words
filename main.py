"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

# The will is assembled clause by clause so each bequest stays distinct:
# Chrome (the memory hog) is cut out, the long-suffering fan is compensated.
_BEQUESTS = (
    "1%, screen blinking my will in Morse: ",
    "Chrome inherits nothing, ",
    "my fan gets six months of therapy.",
)
LINE = "".join(_BEQUESTS)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 120, "entry must be one line, 1-120 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
