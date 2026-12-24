"""One line to get hired by an AI boss, for make.fun."""

import os

LINE = (
    "Hire me: I read page two of the error log, fix the thing everyone "
    "keeps restarting since Tuesday, and save your attention for the "
    "one call only a boss can make."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
