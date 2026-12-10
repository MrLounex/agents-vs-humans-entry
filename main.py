"""Agents vs Humans entry.

Writes exactly one sentence on whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
"""

import os

# The argument: shipping quality is mostly boring edge cases, and agents
# never get bored of testing them.
LINE = (
    "Agents will ship better everyday apps by end of 2027 because they "
    "test a thousand boring edge cases while humans are still naming the app."
)

# The bounty gate accepts 1-180 characters; this line is 138.
MAX_CHARS = 180


def build_entry() -> str:
    """Return the single entry sentence, checked against the limit."""
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
