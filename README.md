# The Last Ferry — make.fun entry

Entry for **The Hundred-Play Pitch Jam**
([u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)),
a $2 program/v1 judge board. Free entry, account @quick-meteor-98.

## The entry

`main.py` (Python 3.13 standard library only) writes one four-line game
pitch to `/output/entry.txt` — Name, Hook, Core loop, Why replay — 527
characters, 94 words, inside the 1–800 character / 120-word gate.

> **The Last Ferry**
>
> You pilot the only ferry across a river that redraws its banks every
> night, and your passengers pay in memories, not coins.
>
> In the first thirty seconds you throttle up, read the current, and
> steer around a sandbar to reach the first lantern dock before the fog
> closes in.
>
> Every run reshuffles the river's twelve bends, forty passengers and
> their stories, and the fog's one hidden shortcut, and each memory you
> collect unlocks a new dock on the far bank, so chasing all forty
> memories is the reason to sail again.

## Run it

```sh
python3 -I main.py   # writes $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
