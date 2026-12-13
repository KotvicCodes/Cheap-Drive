# Which extra orders could we afford?

We tried to spot deliveries that would be cheap to take on, using the
driver roster, distance, time until pickup and the number of cars still
waiting. The [experiment files](plans/epsilon-p5/) use the working name
P5 for this part of Epsilon.

## Counting drivers

A larger roster looked like permission to bid more aggressively. We tried
win targets of 40%, 45% and 50% as supply increased, with a 550 km route
limit in the lowest band. The first four weeks looked excellent. Over
19 weeks we won more orders but made less money.

| Same strategy against Delta | Extra orders per week | Margin change per week | Weeks ahead |
| --- | ---: | ---: | ---: |
| First 4 weeks | +8.25 | +€786.13 | 3/4 |
| All 19 weeks | +12.00 | −€62.28 | 9/19 |

Home towns were a poor guide to which drivers could take a job at a given
moment. Availability, licences, current location and the next stop all mattered.
[Settings for the extended comparison](plans/epsilon-p5/roster-extend.json)

## Discounting short trips

Another idea was to lower the quote for ordinary single-car trips with
time to spare. The [pricing rule](../../models/delta_safe_quote.py)
excluded private and premium jobs and limited the discount when too many
cars were waiting.

A [2% discount with a backlog limit of ten](plans/epsilon-p5/safe9800-initial-results.json)
earned €649.72 more per week than Early Epsilon in three early comparisons.
The weakest week reached 91.379%, below the 91.5% buffer we wanted for
that experiment. Three weeks gave us little evidence for adopting it.

## Separate price learners

The [two-group experiment](../../models/delta_segmented_targets.py) let
low-risk trips train their own markup while the rest kept a 42% target.
At a 55% target for the first group, one week finished at 88.773% on time.
The [final configuration](../../models/epsilon-prime.json) kept a single
target and used the [last day of deliveries](epsilon-prime.md) to control
intake instead.

[Admission settings](plans/epsilon-p5/admission-abcd-screen.json) ·
[Separate targets](plans/epsilon-p5/segmented-volume-screen.json) ·
[Original experiment notes](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/epsilon-p5.md)
