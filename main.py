"""The Moon Finally Answers Back — entry writer (stdlib only).

The line lives as one template whose two slots are filled from named
constants: the Moon's age (why it is tired of being wished on) and the
one courtesy nobody ever returns (the comeback). Rendering and
validation are separate steps, and validation runs BEFORE any file
is written; a bad render exits nonzero and writes nothing.

Gate (RULES.txt): /output/entry.txt, UTF-8, 1-240 characters, not
only white space. This line: 83 characters / 83 bytes — deliberately
short of the budget, because the brief rewards a line that wastes
nothing, not one that fills the allowance.
"""
import os
import sys

MAX_CHARS = 240
TEMPLATE = "{age} of wishes, and not one of you has ever wished me {gift} back."

# Named slot values: the Moon's age, and the courtesy it never receives.
AGE = "Four billion years"
GIFT = "goodnight"


def render_line():
    """Fill the template slots and return the single line."""
    return TEMPLATE.format(age=AGE, gift=GIFT)


def validate_line(line):
    """Check the gate BEFORE writing. Raises on any violation."""
    if type(line) is not str:
        raise TypeError("line must be str, got %s" % type(line).__name__)
    length = len(line)
    if length < 1 or length > MAX_CHARS:
        raise ValueError(
            "line must be 1-%d characters, got %d" % (MAX_CHARS, length)
        )
    if line.strip() == "":
        raise ValueError("line must not be whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "{" in line or "}" in line:
        raise ValueError("line still contains an unfilled placeholder")
    return True


def main():
    line = render_line()
    validate_line(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # newline="" and no trailing newline: the file holds exactly the line.
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
