# How a rehearsal skipped an entire quote window

A dealer gave us 15 simulated minutes to reply. In a practice rehearsal,
the clock jumped forward **25 minutes in one call**. A request could arrive
and expire before the dispatcher had a chance to see it.

## Why the clock jumped

Practice waited for the client to advance time. To mimic a live week,
a second connection called the [pacer](../../final.py) at a target rate.
After a slow HTTP response it tried to catch up to wall time in a single
jump. At the same time, gig updates and quotes were waiting on their own
HTTP calls.

In one case, a request arrived at minute 799 and expired at 814. We sent
the answer while the local clock showed 813, but the rejection came back
at 817. The answer itself took about half a second.

We changed the pacer to advance one world minute at a time. When the
network slows, the rehearsal takes longer. The live final had its own clock
and never used this pacer.

## Ten-minute comparison

We ran the same Delta settings on seed `lateness-control-20261114`, targeting
nine world minutes per second. The third run included a forced restart at
five minutes. The last two rows break down that run.

| run | requests seen | quote attempts | returned results | late (share of results) | slowest quote answer | net won orders |
|---|---:|---:|---:|---:|---:|---:|
| old control, 10 min | 851 | 851 | 851 | 7 (0.82%) | 0.875 s | 289 |
| fixed A, 10 min | 709 | 709 | 709 | 0 (0%) | 0.210 s | 241 |
| fixed B, total 10 min | 723 | 723 | 722 | 0 (0%) | 0.640 s | 242 |
| B before SIGKILL, 5 min | 416 | 416 | 416 | 0 (0%) | 0.640 s | 129 |
| B after restart, 5 min | 307 | 307 | 306 | 0 (0%) | 0.281 s | +113 |

Quote attempts count durable `action_intent` records. One B quote was in flight
at the planned stop and has no return record: its result is **unknown**, not
counted as an accepted quote. Its request arrived at 5156, deadline 5171, while
the stopped practice world reached 5157. All other attempts have receipts.
Shares use the returned-result denominator. Quotes include deliberate declines.
Net won orders match the server score; the post-restart figure is the increment
since the restart snapshot. Gross wins were 293/243/245 for old/A/B, with
4/2/3 cancellations respectively.

“Slowest quote answer” measures monotonic time from consuming the request to
receiving its quote result, including model handling and HTTP, excluding time
already spent in the WebSocket backlog. Maximum observed arrival-to-result
**world-clock** lags were 17 minutes old, 10 A, 11 B before restart and 8 B
after restart. Pacer minutes update when an advance response returns, so these
world-clock measurements have approximately one-tick uncertainty in the fixed
runner. They are not exact server acceptance timestamps.

The old runner reached 9.00 world minutes per second. The revised runs
reached 8.53 and 8.61. They covered less of the week in ten minutes, so
their order counts tell us little about strategy performance. Both revised
runs had zero late replies among the receipts we could verify.

[Restart recovery](final-rejoin-recovery.md) ·
[Fault tests](final-offline-fault-injection.md) ·
[Original timing measurements](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/live-quote-lateness.md)
