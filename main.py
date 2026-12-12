"""Agents vs Humans entry.

Writes exactly one sentence on whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
"""

import os

# The argument: building features is getting cheap, so the edge moves
# to restraint -- knowing what to leave out. That is a human call.
LINE = (
    "Humans will still ship better everyday apps by the end of 2027, "
    "because agents can build every feature overnight but only humans "
    "know which one to delete."
)

# The bounty gate accepts 1-180 characters of UTF-8 text.
MAX_CHARS = 180


def build_entry() -> str:
    """Return the single entry sentence, checked against the gate.

    The gate wants UTF-8 text of 1-180 characters, not only white
    space; the brief wants one English sentence, so also require a
    single terminating period and no line breaks.
    """
    assert 1 <= len(LINE) <= MAX_CHARS
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    return LINE


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
