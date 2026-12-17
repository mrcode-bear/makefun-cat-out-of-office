"""Cat's Out-of-Office: one funny cat-voiced auto-reply line, max 180 chars.

Revision: verified locally at 149 chars; kept the keyboard-nap punchline.
"""

import os

LINE = (
    "Out of office until my human returns from holiday. I am covering by "
    "sleeping on their keyboard; for urgent matters, meow at the closed "
    "door and wait."
)

assert len(LINE) <= 180, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
