#!/usr/bin/env python3
"""One Word for Monday — make.fun bounty entry.

The entry word is "Moonday".

Why Moonday, against the judge's brief (most important first):

1. One word, no spaces. "Moonday" is a single word of 7 letters.
2. It reads as a NAME, not a description, a mood, or a joke. Every
   English weekday name ends in "day", and "Moonday" follows that exact
   pattern, so it reads like a real calendar word. It is also the honest
   etymology: Monday is the Moon's day, and "Moonday" simply says the
   same thing in modern spelling.
3. Easy to say out loud and to remember after hearing it once: two
   syllables, moon-day, and it echoes the word it replaces, so it is
   learned the first time it is heard.
4. Brisk rather than gloomy. The moon is calm and steady, the opposite
   of the dread the old name carries, and the word itself is short and
   bright.
5. It slides into ordinary sentences wherever "Monday" would go:
   "See you on Moonday", "Moonday morning", "next Moonday", "Moonday
   blues". No sentence has to be rearranged for it.

Alternatives considered and rejected:
- "Startday" / "Firstday" / "Newday": descriptions of what the day
  is, not names; they fail criterion 2.
- "Happyday" / "Bluesday": moods, not names; they fail criterion 2
  and have to be explained.
- "Launchday": brisk, but corporate jargon; "launch" is a verb, and
  the word reads like an event, not a day of the week.
- "Dawn" / "Rise": short and brisk, but they do not slide into
  sentences ("on Dawn", "Rise morning" both need rearranging) and
  "Dawn" is already a person's name.
- "Munday": the old Middle English spelling of Monday; reads like a
  typo of the word it replaces, so the judge would hear a joke.

The program is deliberately trivial and fully deterministic: it writes
one constant word to the output file, so repeated runs produce
byte-identical output.
"""

import os
import sys

WORD = "Moonday"


def main() -> int:
    # The gate is strict: UTF-8 text of 1 to 20 characters, not only
    # whitespace, one word with no spaces. Validate before writing so a
    # bad word fails loudly here instead of silently failing the gate.
    if not (1 <= len(WORD) <= 20):
        raise ValueError("entry word must be 1 to 20 characters")
    if not WORD.strip() or any(ch.isspace() for ch in WORD):
        raise ValueError("entry word must be a single word, no spaces")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(WORD)
    # Read back and confirm the file holds exactly the word, byte for
    # byte, so the two grader runs are deterministic by construction.
    with open(target, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != WORD:
            raise ValueError("entry.txt does not hold the entry word")
    return 0


if __name__ == "__main__":
    sys.exit(main())
