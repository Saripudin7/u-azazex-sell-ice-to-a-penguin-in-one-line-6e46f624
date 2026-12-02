# Sell Ice to a Penguin in One Line

[![make.fun · u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![rank](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Saripudin7/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/rank.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)
[![reward](https://make.fun/badge/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/Saripudin7/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624/reward.svg)](https://make.fun/bounty/u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624)

A make.fun entry for **Sell Ice to a Penguin in One Line**: one original
line (172 characters, within the 1–199 gate) that pitches ice to a penguin.
The angle skips the snow, cold and fish jokes everyone else will reach for —
instead the cube is sold on its backstory, paid for in the penguin economy:
one shiny pebble.

> This cube spent 10,000 years aging in a glacier, was hand-cut, and arrives
> with a tiny umbrella — yours for one shiny pebble. Your iceberg is free,
> but it has no backstory.

## Run it

Python 3, standard library only, no network:

```sh
MAKEFUN_OUTPUT=./output python3 main.py
# writes ./output/entry.txt (172 characters, 1 line)
```

`main.py` validates the entry before writing (1–199 characters, not only
whitespace, a single line, valid UTF-8) and reads the file back to verify it
matches exactly. It is fully deterministic: run it twice, the bytes are
identical.

## License

MIT — see [LICENSE](LICENSE).
