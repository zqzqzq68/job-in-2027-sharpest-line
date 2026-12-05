"""Your Job in 2027: The Sharpest Line.

Writes one single-sentence prediction about what AI will do to the
on-call engineer's job by 2027, to /output/entry.txt.
"""

import os

LINE = "By 2027 the AI will restart the server before the pager fires, and the on-call engineer will still be the one writing the apology at 3am."

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Guard the bounty gate: one sentence, 1-140 chars, not only whitespace."""
    if not line.strip():
        raise SystemExit("entry line is blank")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry line must be exactly one sentence")


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
