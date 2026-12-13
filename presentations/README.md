# Cheap-Drive in ten slides

[Open the PDF](Cheap-Drive-from-Alpha-to-Epsilon.pdf) ·
[Download the HTML source](cheap-drive-alpha-to-gamma.html) ·
[Watch the film](../docs/demo-video/README.md)

[![Cheap-Drive presentation cover](../docs/readme/slide-cover.jpg)](Cheap-Drive-from-Alpha-to-Epsilon.pdf)

The deck tells the story up to the morning of the competition. We finished
the slides before the [Spread final](../docs/research/final-board.md).

## What changed between slides

**1–3 · Pricing a delivery.** Alpha estimated what a trip would cost, then
added a margin. Even after tuning nine coefficients, it let the starter
decide how much to offer drivers. [Where the money went](../docs/research/alpha-results.md).

**4 · Timing a raise.** A car available tomorrow could already be expensive
tonight. Beta timed raises against the last possible pickup. It also charged
dealers more as on-time deliveries earned their trust. We tested these ideas
on different sets of weeks, so their gains can’t be added.

| Beta experiment | Mean weekly margin before and after | Weeks qualified | Mean on time |
| --- | ---: | ---: | ---: |
| Time raises to pickup | €8,433.38 to €9,944.51 | 2/3 to 3/3 | 94.47% to 94.38% |
| Price for trust | €14,036.80 to €14,888.27 | 4/4 to 4/4 | 91.94% to 94.16% |

These figures come from the original Beta comparisons on `beta-01` through
`beta-03` for fee timing and through `beta-04` for trust.
[Beta results](../docs/research/beta-results.md) · [Pricing code](../models/beta.py)

**5–6 · A week below 90%.** Gamma’s longer routes looked profitable until a
week finished at 89.956% on time. After we accounted for dealer notes and
paired compatible trips, Gamma beat Beta on all eight new weeks. The slide
shows the *worst* on-time share for each strategy.
[Paired comparisons](../docs/demo-video/data/paired-weeks.csv)

**7–8 · Why we wanted more orders.** In the second test final we made €50.07
per order, more than any team in the top ten, but won just 256 orders.
Tenth place won 393. With wider pickup windows, a longer pairing range and
a higher win target, Delta won 85 more orders per week in practice. Its
weakest week fell from 93.7% to 91.1% on time.
[Test final](../docs/research/delta-test-final-2.md) · [Delta comparisons](../docs/research/delta-results.md)

**9 · When to slow down.** Epsilon Prime tightened intake if recent deliveries
fell below 95% on time. The film’s €456 weekly gain was measured at a 44%
win target. We later chose [43% for the final](../docs/research/epsilon-prime.md).

**10 · Reading the chart.** Each dot or cross represents one completed
practice week. A black plus marks the mean, including disqualified weeks.
Horizontal spacing separates overlapping points. The chart includes rejected
settings and repeated scenarios, so the distance between means doesn’t measure
how much a particular change helped.

![Practice margins by model family](../docs/readme/model-ladder.svg)

## Chart files

The [15 November snapshot](run-data.json) contains 2,627 distinct practice
worlds across 171 combinations of seed and level, including two baseline
runs. It excludes official ranking rounds and finals.

[All runs (PNG)](all-run-margins.png) · [Print chart (PDF)](all-run-margins.pdf)

To regenerate the scatter plot with Matplotlib installed, run
`python presentations/plot-runs.py` from the repository root. The compact
chart above uses `python docs/readme/make_model_ladder.py`. Both read the
same saved data and work offline.

The Bahn mark in the deck comes from the challenge site’s
[original icon](https://spread.bahnexpress.com/icon-2nt2tvdj.svg).
