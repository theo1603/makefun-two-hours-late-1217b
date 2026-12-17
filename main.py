"""Two-hours-late apology line for the boss.

Writes a single short, funny, honest text message to
/output/entry.txt. Deterministic and standard-library only:
the same line is produced on every run, with no randomness,
clock, network, or environment input involved.
"""

from pathlib import Path

# The entry itself: apologetic, specific about the two hours,
# and ends on action (already on the way) rather than excuses.
LINE = (
    "Sorry boss, my alarm snoozed itself into early retirement "
    "and I overslept two hours; I'm dressed and sprinting in "
    "with apology coffee."
)

OUTPUT_PATH = Path("/output/entry.txt")

MAX_WORDS = 25  # bounty says: under 25 words
MAX_CHARS = 180  # bounty says: at most 180 characters


def check(line: str) -> None:
    """Fail loudly if the line ever breaks a bounty limit."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert len(line.split()) < MAX_WORDS, "must be under 25 words"
    assert len(line) <= MAX_CHARS, "must be at most 180 characters"


def main() -> None:
    check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Trailing newline terminates the file; the entry is one line.
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"words={len(LINE.split())} chars={len(LINE)}")


if __name__ == "__main__":
    main()
