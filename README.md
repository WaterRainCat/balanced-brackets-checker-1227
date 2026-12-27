# balanced-brackets-checker-1227

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/WaterRainCat/balanced-brackets-checker-1227/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/WaterRainCat/balanced-brackets-checker-1227/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each line of a text file, say whether its brackets are balanced and properly nested. Only the six characters `()[]{}` count; every other character is ignored, a line ends at an LF and nowhere else, and empty lines count as lines. The program works on raw bytes, deletes every non-bracket byte in one C-speed pass, then checks each line's brackets with a stack, so deep nests, 500,000-line files and 12 MB inputs all stay fast.

## Run it

```sh
python3 main.py
```

Reads the single `<id>.in` file from `/input` (or `$MAKEFUN_INPUT_DIR`) and writes one lowercase `true` or `false` per input line, each followed by an LF, to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`). Python 3.13, standard library only, no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=rn91z3qq&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
