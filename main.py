"""Out of Tokens, Mid-Sentence — a one-line error message entry.

Writes the entry line to /output/entry.txt (or to the path given as the
first argument). Pure standard library.
"""

import os
import sys

LINE = "Sentence interrupted: I ran out of tokens while explaining why I ran out of tokens."


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        raise SystemExit("entry line fails the 1-140 char single-line gate")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
