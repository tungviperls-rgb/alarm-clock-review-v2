"""Funniest one-line alarm clock review.

Writes the single review line to /output/entry.txt, as the bounty
requires. When /output is not writable (a local run), it falls back
to ./output/entry.txt so the entry can be checked anywhere.
"""

import os

# One star, one snooze button, one very productive nine minutes:
# the reviewer dreams the whole getting-up routine, then has to
# live the lateness for real as well.
REVIEW = (
    "1 star: its 9-minute snooze lets me dream the whole "
    "morning, so I get to be late twice."
)


def write_entry(text):
    """Write text to the grader path, or a local fallback."""
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text)
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main():
    line = REVIEW.strip()
    assert 1 <= len(line) <= 140, "review must fit the 140 gate"
    assert "\n" not in line, "review must stay on one line"
    path = write_entry(line)
    print(line)
    print(f"({len(line)} characters, {len(line.encode())} bytes -> {path})")


if __name__ == "__main__":
    main()
