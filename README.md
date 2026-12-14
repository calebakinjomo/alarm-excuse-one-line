# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![Competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/calebakinjomo/alarm-excuse-one-line/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/calebakinjomo/alarm-excuse-one-line/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

A [make.fun](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496) bounty entry: a program that writes ONE funny line — the excuse your alarm clock gave for not waking you, in the alarm clock's own voice.

## The line

> I rang. You didn't move. So I rang your boss instead and told him you quit.

## How it works

`main.py` writes that single line (75 characters) to `/output/entry.txt`, deterministically, and sets the file mode to `0644` so the grader can read it. No network, no randomness, no dependencies beyond the Python standard library.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
