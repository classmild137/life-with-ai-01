"""One original funny line about daily life with AI assistants.

The bounty gate reads /output/entry.txt as UTF-8 text of 1 to 140
characters, so this program writes exactly one line there and also
prints it, which makes a local run easy to eyeball.
"""

import os

# Revised line. The first draft joked that asking an assistant to be
# brief earns a summary plus an offer to expand — true, but a crowded
# angle. This one goes for the fresher, more specific sting: the late
# night you tell it everything, and the cheerful blank slate that
# greets you in the next session, as if none of it ever happened.
LINE = (
    "I told my assistant my deepest fears at 2 a.m.; by morning it "
    "said 'Hey there!' like we were strangers at a bus stop."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
