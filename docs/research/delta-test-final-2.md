# Second test final

[Early Delta](../../models/delta-early.json) finished **42nd of 75 ranked teams**
at 20:00 Helsinki on 14 November 2026. We earned **€12,816.67** on 256 orders.
Only one arrived late. At €50.07 per order we earned more per order than any
of the top ten, but even tenth place won 137 more orders.

| Rank | Team | Gross margin | Orders won |
| ---: | --- | ---: | ---: |
| 1 | Juhus | €19,592.05 | 469 |
| 10 | Team Moonshot | €16,622.58 | 393 |
| 41 | bahn67 | €12,963.14 | 334 |
| **42** | **Guardians of the Moonlight** | **€12,816.67** | **256** |
| 43 | Bidcast | €12,694.24 | 351 |

[Public feed](delta-test-final-2-public.json) ·
[Leaders](../screenshots/test-final-2-leaders.png) ·
[Our row](../screenshots/test-final-2-team.png)

## Did the outage cost us orders?

The runner lost its connection twice and rebuilt its state on simulated
Saturday. The order count stayed flat after it reconnected.

The [trace audit](final-rejoin-recovery.md) found that the last price request
arrived at minute 6,837. The last event before the disconnect came at 7,075.
There were no price requests in the 499 events recovered at restart or in the
1,171 events that followed. The interruption affected a period when drivers
were still making deliveries, but dealers had already stopped asking for quotes.
