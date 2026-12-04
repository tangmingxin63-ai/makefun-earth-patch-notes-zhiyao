"""Planet Earth v2.0 Patch Notes.

One line in the voice of a software changelog for Planet Earth v2.0:
the fix that finally shipped is sleep itself - the release note
reports, with a straight engineer's face, that eight hours of it no
longer feels like twenty minutes. No new features, no apology, just
the oldest bug on the planet marked resolved. The program writes
the line to /output/entry.txt, where the grader picks it up.
"""

import os

LINE = (
    "FIXED: Sleep now restores the advertised amount of energy - "
    "the bug where eight hours felt like twenty minutes is finally "
    "resolved."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
