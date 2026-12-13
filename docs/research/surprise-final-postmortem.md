# The overnight Spread event

The dispatcher was not waiting when a scored event started at **23:00 UTC on 14 November 2026**, seven hours before the final time then published in the repository. By the first recorded connection, **691 of 1,036 requests had already been lost**. Delta recovered some business, but a recovery bug also lowered its starting prices by learning from quotes we had never sent.

Guardians of the Moonlight finished **38th of 41 ranked teams**, with **€2,374.14 margin**, **€9,843.03 revenue**, **89 orders won**, **93.26% on time** and none undelivered. All money here is simulated.

This was a separate event from [the later Spread final](final-board.md), which began at 07:00 UTC on 15 November and ended with Epsilon Prime in 29th place.

## What this record can establish

The original audit was completed on 15 November 2026 against source revision [`e595cdd`](https://github.com/KotvicCodes/Cheap-Drive/commit/e595cdd96e3aa98a96b799f4d1b027745b1cecb8). It used existing traces, offline model execution and read-only API queries. It created no worlds, changed no running processes and published no private trace or credential.

The recovery bug described below was subsequently fixed in [`ca333c0`](https://github.com/KotvicCodes/Cheap-Drive/commit/ca333c0cfc8cb8f09d931dd291f9daca74bda563). Current recovery code requires a quote receipt before recreating submitted-quote state. The historical measurements describe the event revision, not the current implementation.

## How late we joined

The supplied join estimate was simulated minute **4,906**, Thursday 09:46. The first measured snapshot is **4,939**, Thursday 10:19, in decompressed trace row 2. The trace filename records creation at **23:17:11 UTC**. It does not establish the separately supplied 23:12 process-launch estimate.

| At the first recorded snapshot | Requests |
| --- | ---: |
| Already lost | 691 |
| Still open | 7 |
| Yet to arrive | 338 |
| **Whole event** | **1,036** |

We quoted all seven open requests and won four. Across the event, 691 requests received no attempt. Of the 345 attempted quotes, 344 were accepted and one was rejected as already closed. We inherited no orders, gigs, driver positions or financial obligations.

Demand was concentrated in the business week. Requests arrived on Monday through Friday in counts of 219, 204, 227, 207 and 179. The last arrived at minute 6,839, Friday 17:59. The remaining delivery days were not extra selling time.

The earlier 4,906 cutoff is retained for comparison with the original analysis. By then **683 requests, or 65.93% of demand**, had arrived, although only 34.36% of the 14,280-minute simulation had elapsed. Eleven earlier requests were still open, but all expired before the measured connection. Eight of the 353 requests arriving at or after that cutoff also expired before we joined. The remaining 345 were attempted.

At the measured 4,939 cutoff, all 89 wins settled after connection. Four came from requests that arrived before it. Those four eventually contributed **−€2.99**, while later-arriving requests contributed **€2,377.13**. A split by request arrival therefore differs from a split by settlement or ledger time.

## What the missed demand might have been worth

The original audit compared 19 completed Delta practice weeks using the same settings, including the 42% win target, extended pairing, wide windows and private-delivery rescue. These were different secret seeds with earlier orders, established dealer trust and supply activity. They are a benchmark, not a replay of what this event would have earned from an on-time start.

| Measurement using cutoff 4,906 | Overnight event | Practice mean |
| --- | ---: | ---: |
| Whole-week margin | €2,374.14 | €13,760.21 |
| Terminal net orders won | 89 | 341.89 |
| Requests arriving at or after the cutoff | 353 | 375.11 |
| Gross wins from those requests | 89 | 124.53 |
| Margin booked after the cutoff | €2,374.14 | €8,654.51 |
| Eventual margin from requests arriving after the cutoff | €2,374.14 | €5,097.98 |

Money booked after a cutoff includes deliveries from earlier orders. We had none of that earlier work. Comparing eventual margin from later-arriving requests removes that accounting difference, though it cannot remove the effects of lost trust, different seeds or different supply conditions.

The whole-week benchmark gap was **€11,386.07**. In practice, requests arriving before minute 4,906 contributed an average **€8,662.24**, equivalent to **76.08% of that gap**. The remaining comparison was **€2,723.84**. This supports missed demand as the largest measured opportunity, but does not assign a causal euro loss to lateness or the recovery bug.

Using the measured 4,939 boundary instead puts the practice contribution from earlier requests at **€8,832.59**, or **77.57% of the whole-week gap**. Comparing the correctly split later-arrival margins leaves **€2,550.49**. The different cutoff changes the estimate, not the conclusion that most demand had passed before connection.

## The confirmed recovery bug

At the audited revision, recovery called the normal quote logic for historical requests even when no local receipt showed that we had submitted a quote. Later loss events then trained the price learner on these hypothetical bids. See the pinned [replay logic](https://github.com/KotvicCodes/Cheap-Drive/blob/e595cdd96e3aa98a96b799f4d1b027745b1cecb8/recovery.py#L205) and [historical request handling](https://github.com/KotvicCodes/Cheap-Drive/blob/e595cdd96e3aa98a96b799f4d1b027745b1cecb8/recovery.py#L264).

A credential-free reconstruction of the initial snapshot and history, with live actions forbidden, measured the difference.

| Reconstruction | Starting markup | Hypothetical competitive losses | Markup at first live quote |
| --- | ---: | ---: | ---: |
| Audited recovery without prior receipts | 15,000 bps | 621 | 12,000 bps |
| Same history with old requests marked unsubmitted | 15,000 bps | 0 | 15,000 bps |

Replay reached the 12,000-bps floor at minute 669, request R00033, long before connection. The first live markup was **20% below the intended fresh start**. That changed pricing decisions, but we cannot calculate the lost margin without knowing which higher quotes would still have won. The €2,723.84 benchmark gap is not a measured cost of this bug.

The [subsequent fix](https://github.com/KotvicCodes/Cheap-Drive/commit/ca333c0cfc8cb8f09d931dd291f9daca74bda563) keeps requests without receipts as metadata and prevents their losses from training the learner. [Regression tests](../../tests/test_recovery.py) cover a desk that never quoted, mixed real and unsubmitted requests, and recovery of orders and pairs without receipts. Without local state, genuine historical pricing remains approximate because server history omits quote acceptance and rejection.

## What Delta did after joining

The original offline audit reproduced **all 493 action batches exactly** using recorded server receipts in memory. That included quotes, pair withdrawals, posts, fee changes and the rejected quote. The recorded decisions therefore matched the audited model. This does not establish that they were the best decisions.

| Quoting measurement | Result |
| --- | ---: |
| Competitive attempts | 297 |
| Deliberate declines | 48 |
| Accepted attempts | 344 |
| Rejected attempts | 1 |
| Competitive wins | 89 |
| Win rate across competitive attempts | 29.97% |
| Win rate across accepted competitive attempts | 30.07% |
| Comparable practice competitive win rate, pooled | 39.52% |

The configured target was 42%. Pre-connection losses must not be counted as failed live quotes. The 48 deliberate declines were accepted 10× list-price quotes and won nothing. Thirty left too little driver time, eight were trade-ins, seven exceeded route limits, two lacked an eligible long-route option and one exceeded long-route capacity. Their 13.91% share was below the practice comparison's 16.00%.

Competitive option offers had a median price/reference-driver-fee ratio of **1.3399×** and a mean of **1.3691×**, ranging from 0.6098× to 2.2830×. The reference is the server's `referenceFeeCents`, not a competitor's undisclosed bid. The median quote/list-price ratio was 1.2424×. Quoted markup ranged from 12,000 to 13,239 bps, and 113 of 297 competitive quotes used the floor. Of 89 wins, 76 were quoted at zero dealer trust. The final reconstructed learner was 12,577.3476 bps, while the last quote used 12,214 bps.

The runner made **122 posts, 34 withdrawals and 13 reprices**, all accepted. There were 86 bookings across 80 distinct gigs, 79 starts, nine expiries and seven drops. Six bookings were repeats. One booked pair was dropped and split before starting. The final snapshot had 79 completed and 43 withdrawn gigs, with none active.

Pairing remained active after the late join. There were 21 pair posts, 11 pair-booked diagnostics and 11 splits, ten from timers and one from a drop. These are overlapping events, not separate final outcomes. The first pair was posted at minute 4,974 and the first timer split occurred at 5,034.

### Six deliveries were late

All 89 orders were delivered, with no visit failures, no-shows or cancellations. Six were late, leaving **83/89 on time**, or **93.2584%**. The practice weeks averaged 95.674% on time, with a worst result of 91.117%.

| Order | Late refund | Lateness in ledger | Refund event sequence |
| --- | ---: | ---: | ---: |
| R00850 | €36.22 | 780 minutes | 4544 |
| R00756 | €32.04 | 780 minutes | 4564 |
| R00753 | €79.78 | 3,540 minutes | 4751 |
| R00699 | €70.80 | 3,945 minutes | 4965 |
| R00698 | €70.80 | 4,111 minutes | 5001 |
| R00971 | €30.00 | 1,209 minutes | 5041 |
| **Total** | **€319.64** | **6 late orders** | |

The ledger reconciles exactly. **€9,843.03 revenue − €7,149.25 driver fees − €319.64 late refunds = €2,374.14 margin**, or 24.12% of revenue.

All nine gig expiries belonged to four orders that rescue eventually delivered. This was real delivery risk and cost, but the replay found no unexplained live-only dispatch divergence. It also found no malformed-note, missing-order, pair-error or unreachable diagnostics. Notes used original request arrival times rather than connection time.

Five snapshot delivery timestamps differed from streamed delivery event times. For example, R00850's delivery event was at minute 6,982, while the snapshot gave 7,740, consistent with its 780-minute refund. The lateness table uses ledger refund details and the terminal score. The timestamp disagreement is a data-contract discrepancy, not an established client bug.

### One quote missed its window

The log records an **8.70-second handler** at minute 6,269. Request R00861 arrived at minute 6,274 with a deadline of 6,289. Its attempt was rejected as “not open” at trace row 4358, action batch 266. This is consistent with a backlog after the stall, but the journal lacks wall-clock request and response timestamps to prove the delay or its cause.

There was one handler over one second and no HTTP 429s. That timing excludes waiting for stream events and initial rejoin work, so it is not a complete latency measurement. Storage sync, state copying, the action network path and host scheduling were possible contributors at the audited revision. The trace does not isolate them. The demonstrated loss was one quoting opportunity, with no measured euro cost.

## Why the event was confusing

At **2026-11-15 00:20:53.601 UTC**, the original read-only SDK inspection identified world `f361626ab97b2bcdfa5ea` as level 8, kind `final`, with a 23:00 UTC start. Its snapshot was complete at minute 14,280, while `/v1/final` still returned `now=0`. The completed snapshot takes precedence over that stale clock value.

At **00:25:53.748 UTC**, an unauthenticated public leaderboard request showed the same start, ended status and exact score at rank 38, with 41 non-null ranks. Its wall-clock end was **23:34:18 UTC on 14 November**, giving a 34-minute-18-second event.

The [repository schedule at the audited revision](https://github.com/KotvicCodes/Cheap-Drive/blob/e595cdd96e3aa98a96b799f4d1b027745b1cecb8/README.md#L118) listed the final at **08:00 Helsinki / 06:00 UTC on 15 November**, after test finals at 12:00 and 18:00 UTC on 14 November. This event started at **01:00 Helsinki**, seven hours earlier. Known tests and finals used the same endpoint, with no field distinguishing their official status. The audit could establish that this event was scored, but not organiser intent or whether the result would remain the deciding final.

The later [saved final feed](final-board-public.json) records a different event at **09:00 Helsinki / 07:00 UTC**, following the page's announced move from 08:00. The overnight rank must therefore stay attached to its own event rather than being presented as our final Spread placement.

## What we learned

The runner waited for one event and exited. It needed a supervisor to put
it back on standby after a successful run. Watching only the process would
also miss a stalled stream. The useful check was whether the dispatcher was
actually receiving events and answering requests.

We also needed a way to distinguish a request we saw from a quote we sent.
[Recovery](../../recovery.py) now looks for a receipt before rebuilding
the price learner’s record of a submitted quote.

## Audit trail

The original audit used private captures. The trace SHA-256 was
`7c414a76b033379fe8dd9e8245e81e352c5a169b61b68227b619c19c8b24a263`.

Trace row references mean decompressed JSONL rows. The initial snapshot is row 2 and `model_rejoin` is row 1404. The outer snapshot capture has `at=0` because it precedes assignment of the snapshot clock, so `snapshot.now` supplies the measured join minute.

The audit deduplicated 1,391 history events and 3,652 streamed events by sequence, covering **0–5042 without gaps**. Practice events came from `advance_batch.response.events`, and final events from `history_event` and `event`. Ledger `line.cents` reconciled exactly to the terminal score in this event and all 19 practice weeks.

For request-arrival comparisons, all eventual revenue, refunds and costs were attributed to the request's arrival interval. Pair fees without an `orderId` were divided equally between distinct orders in that gig. A pair spanning the cutoff therefore has an approximate allocation, though totals still reconcile. Terminal weekly wins are net of cancellations, while request-group wins count gross win events.

### Retained practice comparison

Only the 19 completed seeds below were included. Rehearsals, incomplete attempts and other settings were excluded. Matching settings do not establish identical runtime source revisions. “Booked after” means ledger money recorded after minute 4,906. “Later requests” means requests arriving at or after that minute, with all their eventual margin assigned back to them.

| Practice seed | Full margin | Net wins | Later requests | Booked after | Later-request margin |
| --- | ---: | ---: | ---: | ---: | ---: |
| delta-f1-s01 | €9,711.04 | 305 | 370 | €5,004.07 | €4,014.41 |
| delta-f1-s02 | €15,218.71 | 363 | 373 | €8,635.82 | €4,320.98 |
| delta-f1-s03 | €14,376.53 | 333 | 387 | €10,523.72 | €5,922.31 |
| delta-f1-s04 | €16,230.16 | 359 | 369 | €11,557.98 | €7,344.13 |
| delta-f1-s05 | €13,499.61 | 340 | 370 | €9,270.58 | €4,453.60 |
| delta-f1-s06 | €18,366.42 | 364 | 371 | €12,957.35 | €7,008.40 |
| delta-f1-s07 | €11,462.67 | 349 | 373 | €7,800.24 | €4,574.89 |
| delta-f1-s08 | €11,575.92 | 338 | 395 | €8,712.37 | €5,325.00 |
| delta-f1-s09 | €15,608.46 | 350 | 374 | €9,655.82 | €7,145.90 |
| delta-f1-s10 | €17,344.20 | 366 | 363 | €10,021.39 | €6,898.33 |
| delta-f1-s11 | €13,098.79 | 321 | 357 | €6,564.61 | €2,648.94 |
| delta-f2-s01 | €16,020.64 | 337 | 365 | €8,848.51 | €3,891.67 |
| delta-f2-s02 | €12,712.21 | 298 | 372 | €9,377.89 | €6,690.72 |
| delta-f2-s03 | €11,161.66 | 375 | 403 | €6,333.11 | €4,648.19 |
| delta-f2-s04 | €14,206.55 | 371 | 405 | €8,342.97 | €4,652.32 |
| delta-f2-s05 | €10,967.42 | 317 | 367 | €5,266.99 | €2,869.32 |
| delta-f2-s06 | €9,894.92 | 312 | 369 | €6,533.91 | €3,922.60 |
| delta-f2-s07 | €16,115.66 | 358 | 378 | €11,909.98 | €7,909.23 |
| delta-f2-s08 | €13,872.46 | 340 | 366 | €7,118.40 | €2,620.60 |
| **Mean** | **€13,760.21** | **341.89** | **375.11** | **€8,654.51** | **€5,097.98** |

The post-cutoff span was 156.233 simulated hours. Live booked margin was €15.20 per hour, compared with €55.39 in practice. Assigning margin by later request arrival instead gives €32.63 per hour for practice. These rates share a denominator for comparison, not a claim that demand continued throughout the delivery tail.

Practice booked margin after the cutoff ranged from €5,004.07 to €12,957.35. Eventual margin from later requests ranged from €2,620.60 to €7,909.23. Neither range establishes what this unseen seed would have earned from an on-time start.
