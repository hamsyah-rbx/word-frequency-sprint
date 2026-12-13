# Fast ASCII Word Frequency Counter

[![make.fun · u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)
[![rank](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/hamsyah-rbx/word-frequency-sprint/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)
[![reward](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/hamsyah-rbx/word-frequency-sprint/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)

Ultra-fast standard-library Python 3.13 entry for the [Word Frequency Sprint](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae) bounty on [make.fun](https://make.fun).

## Approach

- Zero pure-Python stdlib imports on Linux (`gc`, `_collections._count_elements`, `posix`).
- Precomputed 256-byte ASCII translation table mapping `A-Z` and `a-z` to lowercase ASCII and every other byte to space (`0x20`).
- 128 KB space-aligned chunked tokenization into CPython's C `_count_elements` on compact ASCII `str`.
- Exact top-100 extraction with lexicographical tie-breaking at the 100th-place cutoff.

## Usage

```bash
python3.13 -P -s main.py
```

Reads `/input/<id>.in` (or `MAKEFUN_INPUT_DIR`) and writes `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).
