# The Spread challenge

In Bahn’s HackJunction 2026 simulation, a Finnish car dealer asked for
delivery prices. We could quote a different price for each deadline. If
the dealer chose us, we had to find a driver, agree on a fee and get the
car there on time.

## What counted as success

The final was one secret level-8 week. Teams received separate copies of the
same requests, drivers and random events.

Teams ranked by gross margin. The simulation subtracted driver fees,
refunds, penalties, fines, waiting and release costs from revenue. To qualify, a team had to
win at least one order and deliver at least **90% of won, noncancelled orders on time**. Both cars
of a two-car order had to meet their deadlines. The top ten qualifying teams
advanced to a jury judging elegance, clarity, creativity and robustness.

Epsilon Prime finished **29th of 58 ranked teams**, with **€16,760.47 gross
margin, 97.61% on time and 376 orders won**. The final ran on 15 November
at **09:00 Helsinki, 07:00 UTC**, after moving from 08:00. See the
[saved final evidence](research/final-board.md) for the full result.

## How the market worked

| Concept | Meaning |
| --- | --- |
| Request and quote | A dealer offered delivery options. The dispatcher chose prices before the response deadline. |
| Order | Won work with pickup, delivery and vehicle constraints. |
| Gig | A job posted to drivers, with stops, windows and a fee. One driver could move several cars in sequence. |
| Reference prices and fees | Normal-week benchmarks, rather than guaranteed winning quotes or sufficient driver pay. |
| World | One simulated week, with its own drivers, events, clock and score. |

### Prices and scarce drivers

- Levels 7–8 supplied only 26–40% of an average week's drivers. Level 8 also
  distributed them unevenly between towns. Reference prices and fees still
  described a normal week.
- The roster exposed home towns, licences, ratings, completed gigs and drops,
  but not private schedules or public-transport costs. A gig view showed app
  activity, not confirmed availability or a suitable route. Driver IDs changed
  between worlds, so driver-specific learning stayed within a week.
- The level-8 competitor started 26–54% above list price before route, day and
  request effects. Each week included an outage, driver flu, a bulk order and a
  price war. The war cut its usual prices by 20% from 08:00 to 18:00 that day.
  Competitor prices stayed hidden, making wins and losses noisy price evidence.
- Quotes had to arrive strictly before `respondBy`. At levels 4–8, losing a
  quote cost no goodwill but silence did. At levels 1–3, every quote won at the
  first option's list price, so declining required silence. A high quote was
  still a valid bid and could win.
- At level 8, each on-time delivery raised that dealer's willingness to pay by
  1%, capped at 25 orders. A late order halved the count, rounded down. This did
  not guarantee future wins or justify unprofitable early work.

### Hiring drivers

Most gig views arrived early. Raising a fee sent no new notification, and drivers
learned to wait for routine raises. Reposting preserved the order's age and fee
history, so it did not reset this problem.

The API also supported direct offers lasting ten world minutes, with at most
three open per gig and three per driver per day. Nobody read them from
23:00 to 07:00, and expiry did not prove an offer had been read. Cheap-Drive's
selected policies did not implement direct offers. The
[historical Gamma notes](research/gamma-results.md#what-was-kept-and-why)
explain why that proposal was not tested.

## What made a delivery feasible

Notes, site hours, vehicle requirements and stop sequences could make a cheap
route impossible or late.

| Constraint | Consequence |
| --- | --- |
| Notes in Finnish, Swedish or English | Could change readiness, payment release, hours, promises, plates, gearbox and summer-tyre requirements. Relative dates used request arrival. Named weekdays meant 2–6 days later, and word hours followed the dispatch vocabulary. Corrections, negations and typos needed clause-level interpretation. |
| Premium and manual cars | Premium drivers needed a rating of at least 4.8 and 50 completed gigs. Manual cars needed a compatible licence. Premium-driver violations cost €150. |
| Plates and charging | Plates added 30 minutes and charging 40. Electric cars below 30% charge on routes over 200 km needed charging. Omitting it added 90 minutes of lateness and a €100 fine. |
| Private visits | Deliveries used booked slots, with a deadline 30 minutes after the booked hour ended. Missing a private pickup slot did not simply extend it. |
| Dealer hours | Saturday hours were restricted and sites closed Sunday. Opening times mattered at every visit. |
| Pickup warning | `deadline_close` arrived three hours before `lastPickupAt`, leaving limited booking and travel time. After a missed window, `lastPickupAt` could mean the first collectable minute rather than the last on-time pickup. |
| Multi-car gigs | Cars moved sequentially. The span from first pickup to last delivery allowed at most 12 road-driving hours, including repositioning. Plates and charging affected feasibility but did not count toward that cap. Single-car gigs had no such cap. |
| Trade-ins | An old-car pickup immediately after the new-car delivery shared that visit's protection. Separated legs had to meet the private slot. A trade-in exceeding the combined driving cap needed splitting. |

See [examples of pickup notes](research/delta-handoff.md) that changed a trip’s timing.

## Recovery was part of the policy

Orders and gigs could change after posting or booking. The dispatcher had to
track drops, no-shows, failed visits, expiry, forecasts, changed destinations
and cancellations. Cancelling one paired order could withdraw the other car's
gig, requiring reposting. Destination changes also applied to booked or started
gigs and could add driver cost.

Undelivered work earned no revenue and incurred twice its price as a penalty.
A rescue decision therefore needed to consider its extra cost and effect on
qualification, rather than only the original expected profit.

`final.py` implements live final/test-final operation. Gamma/Delta-based models,
including Epsilon Prime, rebuild orders and gigs from snapshots and history,
using matching checkpoints and local quote receipts to recover learner and pair
state. Repeated events are deduplicated. Missing local evidence makes some replay
approximate, and a lost response still leaves an uncertain action outcome.
Preserving `runs/final/` matters. See [final recovery](research/final-rejoin-recovery.md)
for the implementation, checks and limits.

### Practice and final clocks differed

- Practice paused until `advance`. Final time moved independently, including
  while a dispatcher was disconnected. Drivers continued working but unanswered
  requests were lost. A fifteen-world-minute quote window during normal weekday
  daytime lasted only 4.5 real seconds. Other periods used different compression.
- The final used the official client's rate limiting and reconnect support.
  Limits were 20 actions and 50 reads per second with token buckets. Batches
  held at most 50 actions, charged individually.
- A successful HTTP response could still contain `{ok: false, reason}` for an
  individual action. Recovery needed to reconcile orders and gigs before retrying
  uncertain writes. Neither a lost response nor HTTP 200 alone proved success.
- The current runner retries unreachable-server errors and retryable server
  responses, including 409, 429 and 5xx. Clock/score reads and storage sync run
  separately from quote handling to reduce stalls. Rehearsals exercise the stream
  on a paced practice world but cannot fully reproduce an independent live clock.
- The process loaded its model once and exited after one event. Continuous
  coverage required a stable host and a single supervised dispatcher that restarted
  even after success. Editing model JSON was not a hot swap. The
  [unannounced-event post-mortem](research/surprise-final-postmortem.md) explains
  the standby failure and receipt-free replay risk.

## How to read the results

With the same seed, level and timing, two strategies could face the same
week in practice. Public rounds changed the week each time. A reveal gave
us extra details about work we won, but competing prices, drivers’ private
costs and the details of lost requests stayed hidden.

[Strategy history](../PROTOTYPES.md) · [Results](research/README.md) ·
[Offline guide](reference.md)

## Official sources

We used the following event documents in November 2026. The original host has
since replaced them with a thank-you page, so these links record our sources
and no longer open them. The rules took precedence over explanatory pages.

- [Rules](https://spread.bahnexpress.com/kit/RULES.md)
- [Handbook](https://spread.bahnexpress.com/kit/HANDBOOK.md)
- [API reference](https://spread.bahnexpress.com/kit/API.md) and [OpenAPI schema](https://spread.bahnexpress.com/openapi.json)
- [How it works](https://spread.bahnexpress.com/how) and [judging/submission](https://spread.bahnexpress.com/judging)
- [Documentation index](https://spread.bahnexpress.com/llms.txt) and [official kit](https://spread.bahnexpress.com/kit/)
