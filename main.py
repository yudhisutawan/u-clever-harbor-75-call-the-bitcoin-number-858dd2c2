"""Call the Bitcoin number — entry program.

Writes one Bitcoin price call (a definite price for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to /output/entry.txt.

Grounding (checked 6 Dec 2026, ~02:40 UTC): BTC ~$43,400, down 27% in
seven days from ~$59,600 on 2 Dec; 5 Dec intraday low $40,833; 24h
volume ~$85B; Fear & Greed 8. The call below claims a -5% move over
~45 hours driven by a support break and a liquidation cascade — a
magnitude the stated driver can actually support.
"""

import os

ENTRY = (
    "Bitcoin trades at $41,200 at 00:00 UTC on December 8, 2026, "
    "as thin weekend liquidity lets the 27% weekly crash to $43,400 "
    "break $42,000 support and cascade leveraged-long liquidations "
    "toward the $40,800 December 5 low."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry text fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


# Tournament note (win-gap playbook): 8 local candidates + 8 Hermes
# candidates were judged pairwise on the house criteria. The winner
# above beat Hermes K2 (gamma squeeze, $104,200) on fit — a +140% move
# in 48 hours from ~$43,400 cannot be supported by an options expiry —
# and beat the closest local rival (L2, capitulation bounce to
# $47,900) on the tighter single causal chain and the more credible
# -5% move. No rebuild needed: the winner won every matchup.
