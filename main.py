"""Agents vs Humans entry: writes one sentence on who ships better apps."""
import os

LINE = "Agents will ship better everyday apps by end of 2027 because they test a thousand boring edge cases while humans are still naming the app."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
