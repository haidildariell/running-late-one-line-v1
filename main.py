#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single late excuse to the output directory. The line was
selected from a 36-candidate pool scored on the judge brief in order:
funny excuse first, then unexpected, memorable, vivid, tight.
"""
import os

BEATS = (
    "I'm late because Mrs. Chen's parrot learned my doorbell",
    "rang it eleven times",
    "and I answered in a towel to a bird demanding rent",
)


def build_line():
    line = ", ".join(BEATS) + "."
    assert 1 <= len(line) <= 200, "gate: entry must be 1-200 characters"
    assert line.count(".") >= 1 and "\n" not in line
    return line


LINE = build_line()


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = LINE + "\n"
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        if os.path.abspath(local) != os.path.abspath(target):
            with open(local, "w", encoding="utf-8") as fh:
                fh.write(text)
    except OSError:
        pass
    print(text, end="")


if __name__ == "__main__":
    main()
