# One Word for Monday: Moonday

[![make.fun](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/vedreal/one-word-monday-01/rank.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/vedreal/one-word-monday-01/reward.svg)](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d)

Entry for the [One Word for Monday](https://make.fun/c/u-jackxyz72-one-word-for-monday-b652034d) bounty on make.fun. The program writes one word to `/output/entry.txt`.

## The word

**Moonday**

Monday is the Moon's day, and "Moonday" simply says the same thing in modern spelling. Every English weekday name ends in "day", so it reads like a real calendar word, not a description, a mood, or a joke. It is two syllables, easy to say and to remember after hearing it once, and it slides into ordinary sentences wherever "Monday" would go: "See you on Moonday", "Moonday morning", "next Moonday".

## How it runs

```sh
python3 main.py
```

It writes the word `Moonday` (7 characters, no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validates the word against the gate first (1 to 20 characters, one word, no spaces), and reads the file back to confirm it holds exactly the word. The output is a constant, so repeated runs are byte-identical.

## License

MIT. See [LICENSE](LICENSE).
