# Delta could take 85 more orders a week

At the [second test final](delta-test-final-2.md) we made €50.07 per order.
That was more than any of the top ten teams, but we won just 256 orders.
Tenth place won 393. We had two questions. Could drivers handle more work?
And if they could, would the price learner actually win it?

## Why gigs expired

In eleven [Early Delta](../../models/delta-early.json) weeks, we posted
433 gigs a week and 141 expired unbooked. Of 78 late or undelivered orders,
64 had at least one expired gig. The [capacity audit](delta-capacity-levers.md)
found that a driver could often pick up a second car if we let them travel
farther between jobs.

[Delta](../../models/delta.json) allowed transfers up to 90 km and a total
of 12 hours of driving. We offered the full window the dealer allowed and
added a way to rescue overdue private deliveries. A separate
[charging change](delta-dispatcher-bug-verification.md) lost €200 per week
on four weeks and stayed off.

## How much work to bid for

Freeing up drivers barely changed the order count while the learner still
aimed to win 30% of requests. We raised that target in steps. The table
compares each version with Early Delta on the same weeks. The switches
control wider windows, private delivery rescue and extended pairing.

| Win target | Switches | Weeks | Orders/week | Margin vs Early Delta | Weeks ahead | Mean on time | Lowest week | Unranked | Expired gigs/week |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 30% | on | 11 | 260 | +€284 | 9 | 96.8% | 91.7% | 0 | 14 |
| 36% | on | 19 | 302 | +€1,174 | 18 | n/a | 91.4% | 0 | n/a |
| **42%** | **on** | **19** | **342** | **+€1,664** | **17** | **95.7%** | **91.1%** | **0** | **25 (f1)** |
| 46% | on | 11 | 370 | +€1,676 | 10 | 95.4% | 90.2% | 0 | 36 |
| 50% | on | 11 | 397 | +€1,529 | 9 | 94.6% | 89.0% | 1 | 43 |
| 55% | on | 11 | 427 | +€1,666 | 8 | 94.1% | 88.9% | 1 | 48 |
| 36% | off | 4 | 298 | +€151 | 2 | 96.2% | 95.5% | 0 | 178 |
| 42% | off | 4 | 335 | +€317 | 3 | 96.3% | 95.5% | 0 | 212 |
| 50% | off | 4 | 384 | −€46 | 1 | 94.5% | 93.4% | 0 | 255 |

We chose **42%**. On the eleven screening weeks it earned €1,863.53 more
per week. On eight new weeks it earned €1,389.22 more and beat Early Delta
seven times. The combined gain was **€1,664 per week**. We went from 257
orders a week to 342, while mean on-time delivery slipped from 96.9% to
95.7%. Expiries fell to 25 a week on the original eleven weeks.

At 46%, the weakest week cleared the minimum by just 0.2 percentage points.
Both higher targets failed a week. Cutting the target to 30% above 25 open
orders helped one difficult week but cost about €190 per week across all
19. We left it out and [tried other ways to limit risk](epsilon-tuning.md).

## Earlier work on pickup windows

Before raising the target, we had corrected a few
[misread dealer notes](delta-handoff.md) and changed how we handled
orders with no pickup window left. The dispatcher searched for a later
visit that still respected readiness, business hours and private pickup
slots. These two changes turned Gamma into Early Delta.

The combination earned **€682 more per week** across eleven new weeks,
beating Gamma in all eleven. We chose the combination after seeing the
first seven. These weeks later became the screening set for the 42% target.

| Seed | Gamma | Early Delta | Difference | On time, Gamma → Early Delta |
| --- | ---: | ---: | ---: | --- |
| `delta-f1-s01` | €7,353.40 | €8,178.10 | +€824.70 | 97.0% → 96.6% |
| `delta-f1-s02` | €11,918.61 | €13,468.72 | +€1,550.11 | 96.3% → 97.8% |
| `delta-f1-s03` | €11,620.83 | €12,000.00 | +€379.17 | 98.4% → 98.0% |
| `delta-f1-s04` | €14,102.64 | €14,357.99 | +€255.35 | 98.5% → 98.5% |
| `delta-f1-s05` | €10,663.96 | €11,063.43 | +€399.47 | 97.2% → 97.2% |
| `delta-f1-s06` | €15,844.85 | €16,630.83 | +€785.98 | 97.0% → 97.0% |
| `delta-f1-s07` | €10,001.28 | €12,015.18 | +€2,013.90 | 94.9% → 93.7% |
| `delta-f1-s08` | €10,566.66 | €10,586.94 | +€20.28 | 97.2% → 97.2% |
| `delta-f1-s09` | €12,836.87 | €13,601.21 | +€764.34 | 97.4% → 98.5% |
| `delta-f1-s10` | €13,810.94 | €13,962.56 | +€151.62 | 98.6% → 97.8% |
| `delta-f1-s11` | €9,770.47 | €10,128.71 | +€358.24 | 97.1% → 97.1% |

Across all 27 pairs, including the earlier trials, the gain was €518 per
week. The two repairs were usually tested together, so those totals cannot
tell us what each one was worth.

[Other pricing experiments](delta-testing-plan.md) ·
[Round 9](delta-board-round9.md) · [Round 10](delta-board-round10.md) ·
[Full event notes](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-results.md)
