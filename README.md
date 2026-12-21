# Sleeping Alarm Excuse

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/janiyabautista613/sleeping-alarm-excuse-dec21/rank.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/janiyabautista613/sleeping-alarm-excuse-dec21/reward.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A tiny program for the make.fun bounty
[Funniest Excuse for Sleeping Through Your Alarm](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c).

`main.py` writes exactly one short line — an excuse someone could
actually mutter half asleep, with a believable detail (a cat asleep
on the phone) and the payoff saved for the last few words — to
`/output/entry.txt`, as the competition requires. The line is a
single line of at most 140 characters, checked in the program itself
before anything is written.

## Run it

```sh
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py   # local test
cat /tmp/out/entry.txt
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
