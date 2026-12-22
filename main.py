#!/usr/bin/env python3
"""Emit the one-line entry for the mosquito at 3 a.m. comedy contest.

The line is spoken by the mosquito itself and names all three things the
judge brief demands: the time (3:04), the place in the room (the bedside
lamp), and the bite spot (your knuckle). Between them sits the universal
one-second ritual -- a slap aimed at a buzz that lands on a partner's
pillow instead -- and the partner's running verdict, "Strike two.", which
implies this has happened before and one more ends something. The program
validates the line against the competition gate (1-100 characters, one
line, plain ASCII, no tabs) before writing it atomically.
"""

import os
import sys
import tempfile

MAX_CHARS = 100
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# The line is built from three beats: the counted scene (exact time, room
# detail, the misaimed slap), the mosquito's own act (the bite on a
# specific knuckle), and the partner's quoted verdict that keeps score.
# Keeping them as separate constants makes the structure explicit and lets
# render() validate the exact joined string that gets submitted.
SCENE = "3:04, bedside lamp: you slapped her pillow at my buzz;"
BITE = "I bit your knuckle,"
VERDICT = "she said, 'Strike two.'"

ENTRY = SCENE + " " + BITE + " " + VERDICT


def validate(text):
    """Return a list of gate violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    # The judge brief requires the time, the room detail and the bite spot
    # to be named; fail loudly if an edit ever drops one of the three.
    for required in ("3:04", "bedside lamp", "knuckle"):
        if required not in text:
            problems.append("entry must name %r" % required)

    return problems


def render():
    """Join the three beats, then validate the combined line.

    Raises ValueError listing every gate violation, so a bad edit to any
    beat fails loudly instead of producing a silent bad entry.
    """
    line = SCENE + " " + BITE + " " + VERDICT
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def main():
    try:
        line = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
