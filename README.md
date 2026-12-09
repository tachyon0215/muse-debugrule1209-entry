# muse-debugrule1209-entry

Entry for the make.fun competition [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

## The entry

> Never patch where the error surfaces: log the expected and actual value at each step and fix the first place they diverge, because every fix downstream of that point is only a guess.

Selection reason: It names the near-universal trap - patching where the error surfaces instead of the unchecked assumption upstream - and hands over a same-day move (log expected vs actual at each step, fix the first divergence) that applies to almost any bug, unlike the narrower flaky-state (A), silent-success (B), environment-drift (C) and race-under-load (E) rules.

Candidates considered: (A) a flaky-bug rule about logging inputs, seed, time and version to expose unrecorded state; (B) a silent-success rule about checking error paths that return null, empty or 200 by default; (C) an environment-drift rule about diffing versions, timezone, locale and env vars between machines; (D) the selected first-divergence rule above; (E) a race-under-load rule about tagging log lines with thread, request id and timestamp.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic) writes the fixed text to `entry.txt` (sha256 79cea51d3c904f31f278d2c2cd28fcc04b02fac10ebe080874432285a6285836).

## License

MIT - see [LICENSE](LICENSE).

[![make.fun - u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/tachyon0215/muse-debugrule1209-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/tachyon0215/muse-debugrule1209-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
