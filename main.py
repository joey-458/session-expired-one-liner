#!/usr/bin/env python3
"""Entry for make.fun's Your Session Has Expired bounty.

Writes one line, at most 199 characters, to /output/entry.txt:
the 'your session has expired, please log in again' notice,
rewritten as funny and as painful as possible.
"""
import os

LINE = "Your session has expired. Please log in again — don't worry, everything you typed is safe, in the sense that it no longer exists."

# The gate the judge applies: UTF-8 text of 1 to 199 characters, not
# only white space, in exactly one line. Check our own output first
# so a bad edit fails loudly here instead of silently at grading.
TEXT = LINE.strip()
assert 1 <= len(TEXT) <= 199, f"line must be 1-199 characters, got {len(TEXT)}"
assert "\n" not in TEXT, "line must be a single line"
TEXT.encode("utf-8")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
