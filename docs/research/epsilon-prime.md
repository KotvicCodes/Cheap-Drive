# Why we chose a 43% win target

[Epsilon Prime](../../models/epsilon-prime.json) was our dispatcher for
[round 12](epsilon-prime-board-round12.md) and the [Spread final](final-board.md).
The target tells the price learner how much work to chase. It doesn’t guarantee
a particular share of orders.

## The last experiment

An earlier version of Prime targeted 44%. It qualified on all
[38 paired weeks](epsilon-tuning.md), but on one of them it was just
0.093 percentage points above the cutoff. We picked eight weeks we already
knew, including that one, and changed only the win target.

| Target | Orders per week | Gross margin per week | Worst on time | Weeks qualified |
| ---: | ---: | ---: | ---: | ---: |
| 42% | 357.0 | €12,695.06 | 89.91% | 7/8 |
| **43%** | **364.6** | **€13,165.12** | **91.38%** | **8/8** |
| 44% | 366.4 | €12,733.48 | 90.09% | 8/8 |
| 45% | 373.4 | €12,882.25 | 90.36% | 8/8 |
| 46% | 374.6 | €12,273.16 | 87.26% | 6/8 |

At 43% we gave up fewer than two orders a week against 44%, earned
**€431.64 more per week** and raised the worst on-time share by 1.29
percentage points. Five of the eight weeks earned more. The table includes
gross margin from disqualified weeks. We used these results to choose a
setting, so the gain is specific to these eight weeks.

[Scores and settings](plans/epsilon/prime-win-sensitivity-results.json) ·
[Change to 43%](https://github.com/KotvicCodes/Cheap-Drive/commit/6c1822e97409b9d6fcc6b07e05a7c34dcce21932)

## When deliveries start slipping

The [intake rule](../../models/epsilon_breaker.py) looks back 24 simulated
hours. Once it has at least 20 resolved orders in that window, an on-time
share **below 95%** switches the dispatcher to a quieter policy for the
rest of the week. A late refund can count before the car arrives. Repeated
events don’t give the same order a second vote.

The dispatcher caps its target at 42%, stops accepting new trade-ins,
restores the shorter discount range and tightens pickup requirements.
It keeps existing jobs, bookings and the wider pairing policy. Drivers
already on the road can finish their assignments.

The [recovery tests](../../tests/test_epsilon_prime.py) rebuild the same
state from full history, a checkpoint before the switch and a checkpoint
after it. All three paths must remember the switch without resending old
quotes.
