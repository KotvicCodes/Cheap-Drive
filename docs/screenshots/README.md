# Week reports and standings

## Inside a practice week

These four images show one completed level-4 practice week from the fixed-price baseline, with €100 dealer quotes and €150 driver fees per car, seed `cheap-drive-review-1`. They illustrate the report interface, not competitive strategy performance.

![Order history with notes, deadlines and ledger entries](week-history.png)

| Image | What it shows |
| --- | --- |
| [Overview](week-overview.png) | Dark theme at 1280px, with source details, summary metrics, cumulative ledger, daily money, score checkpoints, request heatmap and reconciliation |
| [Orders](week-orders.png) | Request and order explorer with filters, daily distribution and a dense table |
| [Order history](week-history.png) | Cropped drawer with facts, options, legs, linked ledger entries and daily activity |
| [Mobile overview](week-mobile.png) | Cropped overview at 390px |

These were captured from a compact report copy that omitted the embedded original-byte attachment to fit the preview renderer's size limit. Its banner discloses the omission and disables the original-byte download. The complete standalone report and exact original source remain local in ignored `runs/`.

## Spread final

**15 November 2026, 09:00 Helsinki / 07:00 UTC.** The final moved from the earlier 08:00 Helsinki schedule. The feed records a wall-clock end of 09:34:18 Helsinki and an ended result of **€16,760.47 margin, 376 orders and 97.61% on time**. There is no House benchmark in the final feed.

| Image | What it shows | Evidence time, UTC |
| --- | --- | --- |
| [Final totals](final-totals.svg) | Top ten and our two neighbours on either side | Feed retrieved 2026-11-15 07:55:28.929 |
| [Final leaders](final-leaders.png) | “The final”, ended status and leading teams | Captured 2026-11-15 07:58:29 |
| [Our final row](final-team.png) | Rank 29 and neighbouring teams | Captured 2026-11-15 07:56:53 |

[Final result, frozen JSON, model provenance and offline chart recipe](../research/final-board.md).

The [overnight event](../research/surprise-final-postmortem.md) started eight hours earlier, at 23:00 UTC on 14 November. Its 38th-place result is separate from this final. No screenshot of that event is indexed here.

## Ranking rounds

These are level-8 ranking rounds, each covering five secret weeks. Totals from different rounds or the single-week final are not a controlled model comparison. Within a round, each runs chart compares the same numbered weeks against the leader at retrieval.

| Round and model | Position in the saved visuals | Later status | Charts | Public-page captures | Record |
| --- | --- | --- | --- | --- | --- |
| 12, Epsilon Prime | 34 of 51, €69,640.20, 97.25% on time | Latest saved feed still labels it `current`, with no closed flag | [Totals](round12-totals.svg), [runs](round12-runs.svg) | [Leaders](leaderboard-round12.png), [our row](leaderboard-round12-team.png) | [Round 12](../research/epsilon-prime-board-round12.md) |
| 11, Early Epsilon | 28 of 44, €69,301.34, 95.85% on time | Closed at 32 of 48, same score | [Totals](round11-totals.svg), [runs](round11-runs.svg) | [Leaders](leaderboard-round11.png), [our row](leaderboard-round11-team.png) | [Round 11](../research/epsilon-board-round11.md) |
| 10, Delta | 31 of 45, €72,322.03, 96.27% on time | Closed at 38 of 58, same score | [Totals](round10-totals.svg), [runs](round10-runs.svg) | [Leaders](leaderboard-round10.png), [our row](leaderboard-round10-team.png) | [Round 10](../research/delta-board-round10.md), [closed result](../research/epsilon-board-round11.md#previous-rounds) |
| 9, Delta | 31 of 52, €75,763.55, 96.72% on time | Closed at 34 of 56, same score | [Totals](round9-totals.svg), [runs](round9-runs.svg) | [Leaders](leaderboard-round9.png), [our row](leaderboard-round9-team.png) | [Round 9](../research/delta-board-round9.md), [closed result](../research/delta-board-round10.md#standings-snapshot) |
| 8, Early Delta | 37 of 58, €55,639.62, 96.96% on time | Closed at 44 of 67, same score | [Totals](round8-totals.svg), [runs](round8-runs.svg) | [Leaders](leaderboard-round8.png), [our row](leaderboard-round8-team.png) | [Round 8](../research/delta-board-round8.md), [closed result](../research/delta-board-round9.md#previous-rounds) |
| 7, Gamma | 32 of 45, €66,880.48, 96.75% on time | Closed at 41 of 62, same score | [Totals](round7-totals.svg), [runs](round7-runs.svg) | [Leaders](leaderboard-round7.png), [our row](leaderboard-round7-team.png) | [Round 7](../research/gamma-board-round7.md), [closed result](../research/delta-board-round8.md#standings-snapshot) |
| 6, Beta | Historical snapshot | No later result established here | [Totals](round6-totals.svg), [runs](round6-runs.svg) | None retained here | Retrieval time in the charts |

The saved images preserve their original positions. Closed-round corrections belong to the later records linked above. Round 12's separate page counter of 65 of 67 teams complete is not its ranked denominator of 51.

### Retrieval and capture times

Round labels are in Helsinki time. All evidence times in the table below are UTC. Feed retrieval and image capture are separate observations, and an open board can change between them.

| Round | Page label | Feed retrieved | Leaders captured | Our row captured |
| --- | --- | --- | --- | --- |
| 12 | Sunday 06:00 | 2026-11-15 07:55:28.783 | 2026-11-15 07:58:45 | 2026-11-15 07:57:18 |
| 11 | Sunday 03:00 | 2026-11-15 03:16:23.416 | 2026-11-15 03:16:31 | 2026-11-15 03:16:47 |
| 10 | Sunday 00:00 | 2026-11-14 23:13:42 | 2026-11-14 23:14:25 | 2026-11-14 23:14:11 |
| 9 | Saturday 21:00 | 2026-11-14 21:34:23 | 2026-11-14 21:35:12 | 2026-11-14 21:35:40 |
| 8 | Saturday 18:00 | 2026-11-14 17:53:55 | 2026-11-14 17:53:55 | 2026-11-14 17:53:26 |
| 7 | Saturday 15:00 | 2026-11-14 15:05:59 | 2026-11-14 15:07 | 2026-11-14 15:07 |
| 6 | Saturday 12:00 | 2026-11-14 13:20:20 | None | None |

Round 11's runs launched at 05:00 Helsinki, two hours after its page label. Its closed result and the latest round-12 standings were retrieved together at 2026-11-15 07:55:28.783 UTC.

## Test final 2

**14 November 2026, 20:00 Helsinki / 18:00 UTC.** Early Delta finished **42nd of 75 ranked teams**, with **€12,816.67 margin**, **256 orders** and **99.61% on time**. The page shows rounded €12,817 and 99.6%.

| Image | What it shows | Capture time, UTC |
| --- | --- | --- |
| [Test-final leaders](test-final-2-leaders.png) | “The final”, ended status and leading teams | 2026-11-14 18:41:23 |
| [Our test-final row](test-final-2-team.png) | Rank 42 and neighbouring teams | 2026-11-14 18:41:39 |

The [test final](../research/delta-test-final-2.md) included a restart.
The [trace audit](../research/final-rejoin-recovery.md) found no price
requests during the outage or after the runner reconnected.

## Capture provenance and reproduction

Leaderboard PNGs preserve the original public page, with scrolling only and no changed data, hidden rows, cropping or annotations. Final and round 8–12 captures use a 1280 × 1000 CSS-pixel viewport, with 2560 × 2000 image pixels documented for the final and rounds 9, 10 and 12. Test-final captures use a 1280 × 1000 viewport. Round-7 captures are documented in its linked record.

Totals charts show the top ten and our neighbours. Ranking-round totals also include the unranked House benchmark. Run charts compare our five runs against Juhus, except round 11 against Seekers and round 7 against source-exp.

Offline reproduction is available in the [final and round-12 recipe](../research/final-board.md#rebuild-the-charts-offline), [round-10 renderer](../../tests/make_round10_charts.py) and [round-9 renderer](../../tests/make_round9_charts.py). The round records carry the remaining source and provenance details.
