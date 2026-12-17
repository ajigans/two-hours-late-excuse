"""Writes one excuse, under 25 words, for waking up two hours late."""

import os

LINE = ("Sorry I'm late — my alarm clock and I are in couples therapy, "
        "and today it chose violence: silence.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one message"
    assert len(line.split()) < 25, "the entry must stay under 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
