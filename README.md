# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/mizuseii/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/mizuseii/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One original sentence for make.fun's "One Sentence to Grow AgentQuest" bounty ($10, top 6 paid): a streak badge that turns daily check-ins into progress toward a mint — and makes missing a day cost the streak.

> Add a streak badge that mints only after seven consecutive daily check-ins, so each check-in is one step toward a badge on the profile and missing a day resets the streak.

## Run it

```sh
python3 main.py
```

This writes the entry sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`). Deterministic, Python 3.13 stdlib only, no network, no secrets.

## Why this sentence

- **Clear idea:** a streak badge tied to the check-in loop — more check-ins, more mints.
- **Buildable step:** a badge that mints only after seven consecutive daily check-ins, shown on the profile.
- **Cause that holds up:** each check-in is visible progress toward the badge, and the reset makes skipping a day costly — so people come back every day instead of checking in once.
- **Works with AgentQuest:** builds on its existing profiles, badges, and check-ins; nothing is replaced.
