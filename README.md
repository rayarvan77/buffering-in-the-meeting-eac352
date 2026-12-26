# Buffering in the Meeting

[![make.fun](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/rayarvan77/buffering-in-the-meeting-eac352/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/rayarvan77/buffering-in-the-meeting-eac352/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

An entry for the one-line excuse contest on [make.fun](https://make.fun):
the funniest clean excuse for dozing off in a work meeting, in at most
160 characters.

## The idea

Everyone has felt a meeting load slower than a video on hotel wifi.
The excuse reframes closed eyes as a loading screen and pins the blame
on the Q3 forecast, so it sounds like something blurted out while
still half asleep rather than a prepared joke.

## Running it

`main.py` uses only the Python standard library. It checks the line
fits the character limit, creates `/output` if needed, and writes the
excuse to `/output/entry.txt` exactly as the grader expects:

```sh
python3 -P -s main.py
```

The output is deterministic: every run writes the same single line.

## License

MIT, see `LICENSE`.
