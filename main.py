"""The Worst Sentence in a Code Review.

Writes exactly one line to entry.txt in the output directory:
the single worst sentence a person could hear in a code review.
"""

import os

# Gate: the entry line must be 1-280 characters of UTF-8 text.
MAX_LINE_CHARS = 280

LINE = "I rewrote your whole PR over lunch, so just close this one and review mine instead."

assert 1 <= len(LINE) <= MAX_LINE_CHARS, "entry line must be 1-280 characters"


def resolve_output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./output"


def main():
    # The line is a single sentence with no embedded newline, so the
    # output file holds exactly one line plus its trailing newline.
    assert "\n" not in LINE and "\r" not in LINE
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
