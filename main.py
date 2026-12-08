"""make.fun entry: Your Houseplant's One-Line Review of You.

Stdlib only, deterministic, no network. Writes the single review line
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

LINE = (
    "He talks to me daily, waters me never, and still introduces "
    "me to guests as 'thriving' — I have learned to live on compliments "
    "and window light."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not LINE or not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if LINE.strip() != LINE:
        print("error: entry line has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 199:
        print(f"error: entry line is {len(LINE)} chars, must be 1-199",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        print(f"error: MAKEFUN_OUTPUT_DIR is not a directory: {out_dir}",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
