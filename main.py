"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing.

Writes the single judged line to /output/entry.txt in the grader,
falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 280

# Revised into a proper grievance: called only in rain, dumped wet
# in a corner after, and a puddle with better boundaries as the exit.
LINE = (
    "Sorry I vanished: you only call when it's raining, you shove me "
    "in a wet corner after, and frankly I saw a puddle with better "
    "boundaries — I needed one storm to myself."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check(line):
    """Guard the gate: one clean line, at most 280 characters."""
    if "\n" in line or not line.strip() or line != line.strip():
        raise ValueError("entry must be one clean non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main():
    check(LINE)
    path = output_path()
    # Byte-exact UTF-8; only our file is chmodded, never /output.
    payload = (check(LINE) + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    main()
