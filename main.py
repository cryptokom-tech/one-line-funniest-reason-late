"""Entry for the make.fun bounty "One Line: The Funniest Reason You Are Running Late Today".

The gate: write exactly one line of 1-200 characters to /output/entry.txt.
The line is written, then read back and compared to the original; the script
exits 1 if the round-trip content differs, so a truncated or altered write
is never silently accepted.
"""

import os
import sys

LINE = "I got stuck behind a funeral procession for a goldfish \u2014 the whole street stopped, even the dogs."


def main():
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print("error: line must be 1-200 characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: round-trip mismatch in /output/entry.txt", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
