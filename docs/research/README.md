# Spread results and experiments

[How the strategy evolved](../../PROTOTYPES.md) explains the five models.
The notes here cover two different questions. The public results show where
we placed. To measure the effect of a change, we ran two strategies on the
same simulated week and compared their margins.

## Competition results

In the [15 November final](final-board.md), Epsilon Prime finished **29th of
58** with €16,760.47 over **one** secret week. Each ranking round below used
**five** secret weeks. All five qualified in each round we entered.

| Round | Strategy | Gross margin | On time | Orders | Rank |
| --- | --- | ---: | ---: | ---: | ---: |
| [12](epsilon-prime-board-round12.md) | Epsilon Prime | €69,640.20 | 97.25% | 1,779 | 34 / 51¹ |
| [11](epsilon-board-round11.md) | Early Epsilon | €69,301.34 | 95.85% | 1,664 | 32 / 48 |
| [10](delta-board-round10.md) | Delta | €72,322.03 | 96.27% | 1,742 | 38 / 58 |
| [9](delta-board-round9.md) | Delta | €75,763.55 | 96.72% | 1,798 | 34 / 56 |
| [8](delta-board-round8.md) | Early Delta | €55,639.62 | 96.96% | 1,248 | 44 / 67 |
| [7](gamma-board-round7.md) | Gamma | €66,880.48 | 96.75% | 1,383 | 41 / 62 |

¹ Round 12 was still marked current in the last saved feed. Rounds 7 to 11
use closing ranks from the following round’s feed. Some
[charts and screenshots](../screenshots/README.md) show earlier positions.

[Beta](beta-results.md#ranking-round-5-level-8) placed 41st of 65 in round 5
and 45th of 58 in round 6. Both rounds qualified, with
[totals of €50,541.26 and €59,528.62](../demo-video/data/official-rounds.csv).

## Practice experiments

- **Pricing.** [Alpha](alpha-results.md) estimated costs route by route.
  [Beta](beta-results.md) used the dealer’s list price and changed when
  drivers got a raise.
- **Long routes.** [Gamma’s first attempt](gamma-results.md) missed the
  delivery minimum. The [second attempt](gamma-recovery-results.md) added
  pickup constraints and paired deliveries.
- **Capacity.** [Delta](delta-results.md) could take more work after we
  [fixed pickup windows](delta-dispatcher-bug-verification.md) and
  [measured how often jobs expired](delta-capacity-levers.md).
- **Delivery risk.** [Epsilon](epsilon-tuning.md) tested ways to limit new
  work. [Prime](epsilon-prime.md) used the last day of deliveries to decide
  when to slow down.

The [2,627-run chart](../../presentations/all-run-margins.png) includes
rejected variants and repeated weeks. The [experiment plans](plans/)
record the settings used in individual comparisons.

## Running against the clock

- [Practice speed](official-run-performance.md) and [late quotes](live-quote-lateness.md)
  explain why a fast practice run could still miss a live deadline.
- [Test final](delta-test-final-2.md) and [overnight incident](surprise-final-postmortem.md)
  cover a dropped connection and a late start.
- [Restart recovery](final-rejoin-recovery.md) and [offline fault tests](final-offline-fault-injection.md)
  describe what the dispatcher could reconstruct after an interruption.


## Original records

The [event notebooks](https://github.com/KotvicCodes/Cheap-Drive/tree/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research)
preserve the full test plans, pricing specifications and intermediate
results from the weekend.
