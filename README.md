# The Moon Finally Answers Back

[![Bounty](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)
[![Rank](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/hurulsufi12-art/moon-finally-answers-back/rank.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)
[![Reward](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/hurulsufi12-art/moon-finally-answers-back/reward.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1)

One line in the voice of the Moon, answering at last the wishes, howls, and
late-night promises of everyone staring up at it. Wry, old, a little tired of
being wished on — and the comeback lands before the line ends. Five paid places ($2).

## The line

> Four billion years of wishes, and not one of you has ever wished me goodnight back.

83 characters, 83 bytes UTF-8 — inside the 1–240 character gate, deliberately short
of the budget: the brief rewards a line that wastes nothing, not one that fills it.

## How it runs

`main.py` (Python 3 stdlib only) renders the line from a template whose slots are
filled from named constants, validates the gate (1–240 characters, not whitespace
only, single line, no unfilled placeholder) **before** writing anything, then writes
`/output/entry.txt` with no trailing newline:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — renders, validates, and writes the entry
- `README.md` — this file
- `LICENSE` — MIT

## Tests

```sh
python3 -m unittest discover -s ../tests -v
```

13 tests: exact rendered line and byte counts, gate boundaries (240/241),
whitespace-only, embedded newlines, leftover placeholders, wrong types, and
byte-identical output across two runs.
