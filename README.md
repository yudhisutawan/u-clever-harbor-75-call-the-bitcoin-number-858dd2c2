# Call the Bitcoin number

[![Competition](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/yudhisutawan/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/yudhisutawan/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One Bitcoin price call for 00:00 UTC on 8 December 2026: a definite price
plus one sentence of reasoning. `main.py` (Python stdlib only) writes the
call to `/output/entry.txt`.

## The call

> Bitcoin trades at $41,200 at 00:00 UTC on December 8, 2026, as thin
> weekend liquidity lets the 27% weekly crash to $43,400 break $42,000
> support and cascade leveraged-long liquidations toward the $40,800
> December 5 low.

## Why this number

Grounded in the market as of 6 December 2026 (~02:40 UTC): BTC ~$43,400,
down 27% in seven days from ~$59,600 on 2 December, with a 5 December
intraday low of $40,833, ~$85B of 24h volume and Fear & Greed at 8. The
call claims a -5% move over ~45 hours — a magnitude a support break plus
a leveraged-long liquidation cascade can actually support. Eight local
candidates and eight Hermes candidates were judged pairwise on the house
judge's criteria (pair, sharpness, specificity, fit, clarity); this text
won every matchup, beating the closest rival (a capitulation bounce to
$47,900) on the tighter single causal chain and the more credible move,
and beating Hermes' best (a $104,200 gamma-squeeze call) on fit — no
options expiry supports a +140% move in 48 hours from ~$43,400.

## Run

```sh
python3 -S -P main.py   # writes $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
```
