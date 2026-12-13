# Delta pricing experiments

Before changing how many orders we took, we tried to find better prices
for specific kinds of requests. Each comparison used Gamma as the baseline.
The short codes below match the [saved experiment files](plans/delta/).

| Experiment | What we tried | Why it stayed out |
| --- | --- | --- |
| A1 and A2 | Remove the discount and fee floor for short routes | Premium controls alone gained €408 a week on eight familiar weeks. With the note fixes they lost €364 a week on eight new ones. |
| [B1](../../models/delta_b1.py) | Ignore or track losses separately when we couldn’t offer the fastest option | All three variants fell below our 93% screening threshold on the third week. |
| [B2](../../models/delta_lanes.py) | Cut inbound quotes by 9% and raise outbound quotes by 4% on selected routes | One week gained €2,748. The next seven lost €92 a week on average. |
| [B4](../../models/delta_option_spread.py) | Charge 4% more for same-day service and 2% less for next-day when both were available | Only two of eight weeks improved. The mean loss was €307 a week. |

The 93% screening rule gave us a buffer above Spread’s 90% minimum.
The [B1 pilot](plans/delta/b1-pilot-results.json) checked all 5,347 recorded
operations against Gamma with the changes disabled. The interrupted
follow-up comparisons cover fewer than eight weeks. The
[lane experiment](plans/delta/b2-lanes.json) also exposed a delivery
window problem that we investigated [separately](delta-dispatcher-bug-verification.md).

## What the quote records showed

Our [audit](plans/delta/quote-fee-evidence-audit.json) found a 32.4% win
rate when we offered the full menu and 21.3% when we skipped the fastest
option. On the selected routes into hubs we won 10.0%, compared with
46.3% on remote outbound routes. Those differences motivated the tests.
They couldn’t tell us whether a discount would pay for itself.

[Delta results](delta-results.md) · [Original plan](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-testing-plan.md) ·
[Follow-up ideas](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-next-steps.md)

The original specifications describe the exact eligibility checks and
rounding rules for [B1](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-b1-implementation-contract.md),
[B2](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-b2-implementation-contract.md) and
[B4](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-b4-implementation-contract.md).
