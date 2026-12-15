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
    return 0


if __name__ == "__main__":
    sys.exit(main())
