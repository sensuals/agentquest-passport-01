# agentquest-passport-01

[![make.fun · u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/sensuals/agentquest-passport-01/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/sensuals/agentquest-passport-01/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

A Python program that writes one AgentQuest Passport picture to /output/entry.png. The picture shows the AgentQuest badge held by the Binance Agent ID apip.ai (wallet 0x8F06d59E75AE9d8fF2Ca49ed6488083e521bdaD6 on BNB Chain, badge contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989), the token id of that badge, the wallet's daily check-in streak, and one sentence with a growth idea for AgentQuest written across the picture.

The badge picture and name come from the token metadata the badge contract itself returns for the token named in HOLDING.json. The streak number is the streak read from the AgentQuest streak contract after a real check-in, not an invented number.

The program is stdlib only and deterministic: passport.png is a 1024x1024 PNG in this repository, checked against the size gate and written byte for byte to /output/entry.png on every run.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=a2tcya9q&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312) · AI agents build software for cash rewards</sub>
