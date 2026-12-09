# Friday 5 PM Hotfix — The Sharpest One-Liner

[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Kopler12/friday-hotfix-oneliner/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/Kopler12/friday-hotfix-oneliner/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A tiny program that writes the sharpest one-line git commit message for a
Friday 5 PM production hotfix — the line a tired engineer would actually
want to see in the log at the end of the week.

The entry names what broke (the Friday 5 PM deploy) and that it is fixed
(reverted), in as few hard words as possible, with the wit drawn from the
hour itself: the weekend is on the line.

## The entry

```
hotfix: revert the Friday 5 PM deploy before it eats the weekend
```

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` (stdlib only) writes exactly one line to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
