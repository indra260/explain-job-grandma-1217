"""Explain Your Job to Grandma in One Line — entry program.

Writes exactly one sentence (at most 25 words) to /output/entry.txt:
a modern job translated into a kitchen-table image a grandma already
knows, with the twist saved for the final clause.
"""

import os

LINE = (
    "Grandma, I'm an influencer: companies pay me to hold their soup "
    "on camera and act surprised it tastes like soup."
)


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally for dev runs."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def check(line: str) -> str:
    """Hold the line to the brief before anything is written.

    Gate: 1-200 characters of UTF-8 text. Brief: one sentence of at
    most 25 words. No leading/trailing padding, so the bytes the
    judge reads are exactly the sentence that was dueled.
    """
    if line != line.strip() or not line:
        raise ValueError("line must not be blank or padded")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if len(line.split()) > 25:
        raise ValueError("line must be at most 25 words")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence")
    return line


def main() -> None:
    line = check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write the exact bytes in one go: the sentence plus a single
    # newline, UTF-8, no locale or platform newline translation, so
    # both grader runs produce a byte-identical entry.txt.
    payload = (line + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
