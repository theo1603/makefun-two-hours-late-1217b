#!/usr/bin/env python3
"""Write one short text to the boss after waking up two hours late."""

import os

LINE = "Boss, sorry, just woke up. My bed sent a 'five more minutes' invite and I accepted two hours of it. Running now, shirt inside-out."


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 180, "must be 1-180 characters"
    assert len(LINE.split()) < 25, "must stay under 25 words"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"{len(LINE)} characters, {len(LINE.split())} words")


if __name__ == "__main__":
    main()
