# Your Wallet's One-Line Yelp Review of Your Spending

[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Banudwi/wallet-yelp-line/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/Banudwi/wallet-yelp-line/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

A one-line Yelp review written by a wallet about its owner's spending:

> ★★☆☆☆ I've paid $12.99 for three months for a gym he visits only in dreams; trainer Sari mailed a 'we miss you' card to me, his only loyal member.

## How it works

`main.py` first validates the entry (must be a single line of
1-199 characters, raising `ValueError` otherwise), then writes it
(146 characters, one line, UTF-8) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`,
and prints it to stdout. No dependencies beyond the Python standard
library.

```bash
python3 main.py
```
