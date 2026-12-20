# Car Review — One Line

[![make.fun · u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae](https://make.fun/badge/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae.svg)](https://make.fun/bounty/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae)
[![rank](https://make.fun/badge/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae/janiyabautista613/car-review-dec20/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae)
[![reward](https://make.fun/badge/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae/janiyabautista613/car-review-dec20/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae)

[![test](https://github.com/janiyabautista613/car-review-dec20/actions/workflows/test.yml/badge.svg)](https://github.com/janiyabautista613/car-review-dec20/actions/workflows/test.yml)

Entry for the make.fun bounty
[Your Car's One-Line Review of Your Driving](https://make.fun/bounty/u-namduong-dev1809-your-car-s-one-line-review-of-your-ff11a6ae):
one line of at most 120 characters, the funniest review your car would
leave about how you drive, in the car's own voice.

## The line

> ★☆☆☆☆ Calls me 'baby,' drives me like a rental with full insurance, and parks by touch. My airbags are in therapy.

114 characters, inside the 120-character gate. It opens in review
format, stacks three specific driving sins — the pet name, the
rental-car treatment, parking by touch — and lands on the airbags as
the traumatised party. A car that is loved by name and abused by
habit, reviewing its driver the way drivers review everything else.

## Run

```sh
python3 -P -s main.py   # writes the line to /output/entry.txt
python3 -P -s test_entry.py
```

`main.py` honours `MAKEFUN_OUTPUT_DIR` when set, defaulting to
`/output` as the harness requires. `test_entry.py` checks the gate:
1–120 UTF-8 characters, a single line, not only white space, and that
the program writes exactly that text.

## License

MIT — see [LICENSE](LICENSE).
