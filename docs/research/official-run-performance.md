# Where the time went in practice

A faster dispatcher made little difference to the length of an online
week. In two Delta comparisons the runner spent more than 95% of its
wall time waiting for transport and the server.

## Full and fast practice

We compared [Gamma](../../models/gamma.json) with and without `--fast`.
Actions, submission minutes, receipts, events, final scores and final
snapshots matched after removing the world ID.

| Seed | Full margin | Fast margin | Orders | On time | Exact actions / events |
| --- | ---: | ---: | ---: | ---: | ---: |
| `gamma-speed-01` | €7,635.40 | €7,635.40 | 210 | 97.619% | 1,394 / 10,967 |
| `gamma-speed-02` | €6,818.57 | €6,818.57 | 240 | 97.500% | 1,526 / 14,746 |

Gamma needs to wake up to check whether paired trips should split. Fast
mode kept those wakeups. It saved eleven calls per week by skipping daily
scores, the final roster and the reveal. One week dropped from 223 to
211 seconds. The other rose from 224 to 390. With so much variation,
fewer calls alone didn’t predict a faster finish.

## Replaying a saved week

We reduced repeated scans of open orders, avoided building lists of every
live pair and grouped diagnostic writes. The [offline replay](../../scripts/replay_dispatch.py)
compares each action and its submission time with the original trace.
These timings are in seconds.

| Saved week | CPU / in-memory before | After | Durable gzip before | After |
| --- | ---: | ---: | ---: | ---: |
| b5 | 0.309 | 0.251 | 1.019 | 0.812 |
| b6 | 0.364 | 0.290 | 1.070 | 0.886 |
| b8 | 0.349 | 0.268 | 1.058 | 0.858 |
| cap-4200 | 0.431 | 0.348 | 1.227 | 0.966 |

On the event server the same changes left total elapsed time almost
unchanged. The two versions still made the same decisions.

| Seed | Before | After | Time waiting for transport after the change | Actions |
| --- | ---: | ---: | ---: | ---: |
| `delta-f1-s03` | 220.18 s | 223.79 s | 215.83 s | 1,706 |
| `delta-f1-s09` | 224.12 s | 223.78 s | 215.54 s | 1,742 |

## Generating the HTML report

The report’s credential checks used to decode ordinary object keys one at
a time and revisit nested objects repeatedly. Checking plain keys directly
and reusing the checks on child objects reduced processing time. The
benchmark alternated versions over five repetitions.

| Journal | Bytes | Before (s) | After (s) | Reduction |
| --- | ---: | ---: | ---: | ---: |
| Historical journal (3,554 records) | 7,879,926 | 1.525 | 1.134 | 25.6% |
| Historical journal (17,909 records) | 3,196,052 | 0.725 | 0.554 | 23.5% |
| Gamma seed 01, fast | 4,321,009 | 0.860 | 0.603 | 29.9% |
| Gamma seed 01, full | 5,944,302 | 1.162 | 0.829 | 28.7% |
| Gamma seed 02, fast | 4,951,692 | 1.152 | 0.919 | 20.2% |
| Gamma seed 02, full | 6,860,344 | 1.514 | 1.062 | 29.8% |

[Offline report guide](../reference.md) ·
[Rehearsal clock investigation](live-quote-lateness.md) ·
[Full event notes](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/official-run-performance.md)
