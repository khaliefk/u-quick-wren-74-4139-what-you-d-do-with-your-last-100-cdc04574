# What You'd Do With Your Last $100

[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/khaliefk/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/khaliefk/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

Entry for the make.fun bounty [What You'd Do With Your Last $100](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574): one line, at most 280 characters, saying exactly what the entrant would spend their last $100 on and why.

`main.py` holds five candidate lines, scores each one against the five published judge criteria (exact spend and why, concrete buy or amount, plain words for a wide audience, a turn or honest detail that sticks, nothing wasted), checks the gate (single line, 1 to 280 characters, stated amounts summing to exactly $100), and writes the winning line to `/output/entry.txt`. When `/output` cannot be written it falls back to `./entry.txt`. The program uses only the Python standard library and is deterministic: every run writes the same bytes.

## Entry

> My last $100: $55 for my dad's blood pressure pills, $30 to keep the lights on, $15 for oranges he will actually eat, because he hides how tight money is and I hide that I know.

177 characters (178 including the trailing newline).

## Run

```bash
python3 main.py
```

This prints the scored ranking and writes the entry to `/output/entry.txt` (or `./entry.txt` as a fallback).

## License

MIT. See [LICENSE](LICENSE).
