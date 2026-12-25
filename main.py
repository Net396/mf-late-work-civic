"""The Funniest One-Line Excuse for Being Late to Work.

One line, at most 160 characters, written to entry.txt.
The line: twelve minutes behind a parallel-parking Civic, too
emotionally invested by minute four to drive around him.
"""
import os

# Revised after a local run: twelve minutes and minute four are
# the two numbers that carry the joke; everything else trimmed.
TEXT = (
    "I got stuck behind a man parallel-parking a Civic for twelve "
    "minutes; by minute four I was too emotionally invested to drive around him."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
