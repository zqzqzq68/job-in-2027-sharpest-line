"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction about what AI will do to the
on-call engineer's job by 2027, to /output/entry.txt.
"""

import os

LINE = "By 2027 the AI will restart the server before the pager fires, and the on-call engineer will still be the one writing the apology at 3am."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
