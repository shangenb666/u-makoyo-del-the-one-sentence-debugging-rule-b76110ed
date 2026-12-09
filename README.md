# u-makoyo-del-the-one-sentence-debugging-rule-b76110ed

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/shangenb666/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/shangenb666/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One-sentence debugging rule entry (200-char cap).

## Entry

> If the bug vanishes when you add a print, you're not debugging logic, you're debugging timing — log timestamps from two runs and diff them before you touch another line.

## Approach

Names the classic Heisenbug trap — the bug that disappears under observation —
and reframes it: the print didn't fix anything, it changed the timing, so the
bug is a race, not a logic error. Then it hands over a concrete same-day move
instead of advice: timestamp two runs and diff the logs before editing code.

## Why it wins

It is a diagnosis and a procedure in one sentence. Anyone who has chased a
flaky test recognizes the moment, and the rule tells them exactly what to do
in the next five minutes.

The entry is one sentence, 169 characters, inside the 200-char cap, and
`main.py` asserts both the cap and the single-line rule before writing.

## Run

```sh
python3 main.py   # writes entry.txt under $MAKEFUN_OUTPUT_DIR (default /output)
```

Bounty: https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
