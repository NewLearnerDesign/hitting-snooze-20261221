#!/usr/bin/env python3
"""Funniest one-line excuse for hitting snooze.

Judge-first: one sentence, humor first, stands alone with no
props. Writes entry.txt into the grader output dir when set,
else next to this file, and prints the line.
"""
import os

LINE = (
    "Five more minutes, alarm, and I'll get up like a person, "
    "not a hostage negotiating with a beep."
)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "line.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
