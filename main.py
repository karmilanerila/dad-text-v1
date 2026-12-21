"""Write Dad's one-line text reply to /output/entry.txt."""

import os

LINE = (
    "Bring him Sunday. If he owns a level, a plunger, and jumper cables, "
    "he can date my kid. If not, I have tools and opinions."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only whitespace.
    assert LINE.strip()
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
