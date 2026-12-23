# Late Again: The One Line

![make.fun badge](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)
![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rizalarkana77/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rank.svg)
![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rizalarkana77/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/reward.svg)

Entry for the make.fun competition
[Late Again: The One Line](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89).

One line, at most 160 characters -- the funniest excuse for being
late, with a fresh twist and the punch at the very end:

> Sorry I'm late — I arrived 20 minutes early, then sat in my car
> rehearsing how not to look early until I actually was.

No traffic, no alarm clock, no dog. The speaker arrived early and
was undone by vanity: rehearsing how not to look early until the
rehearsal itself made them late -- the last words flip the excuse.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` uses only the Python 3 standard library. It assembles the
line from its beats, validates it (single line, at most 160
characters, every beat intact, punch last), and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output`.
Deterministic: identical bytes on every run.

## License

MIT -- see [LICENSE](LICENSE).
