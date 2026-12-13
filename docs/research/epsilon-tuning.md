# From Delta to Epsilon Prime

[Delta](delta-results.md) could handle 342 orders a week, but a bad week
left little room for error. We tried to protect deliveries without turning
away too much profitable work.

## Taking fewer orders

On the same 19 practice weeks, three ways of restricting new work produced
three different tradeoffs.

| Rule | Weekly margin change from Delta | Weeks ahead | Worst on time |
| --- | ---: | ---: | ---: |
| Unchanged Delta | €0 | 0/19 | 91.12% |
| Lower the win target above 25 open orders | −€189.81 | 5/19 | 91.25% |
| React to projected lateness | −€44.09 | 3/19 | 91.72% |
| Count cars close to missing pickup | −€328.42 | 6/19 | 92.81% |

The last rule looked six hours ahead and lowered the target to 30% or
24% when two or four cars were at risk. It bought the largest safety
margin at the highest cost. We kept looking.

## Early Epsilon

One change was enough for [Early Epsilon](../../models/epsilon-early.json).
Premium cars require especially qualified drivers. We required 24 hours
of pickup slack for those cars, up from ten. The gain looked promising
on the first eight new weeks and shrank after seven more.

| Practice weeks | Weekly margin change from Delta | Weeks ahead | Worst on time |
| --- | ---: | ---: | ---: |
| Original 19 | +€121.69 | 13/19 | 91.67% |
| First 8 new weeks | +€291.38 | 4/8 | 92.05% |
| Next 7 weeks | −€66.34 | 4/7 | 91.50% |
| **All 34** | **+€122.91** | **21/34** | **91.50%** |

We used this version in [round 11](epsilon-board-round11.md). The shorter
filename [epsilon.json](../../models/epsilon.json) still selects Early
Epsilon. The [selective intake experiments](epsilon-p5.md) tested other
ways to decide which orders to take.

## The week that ruled out Medium

[Medium](../../models/epsilon-medium.json) combined a 44% win target with
more flexible pairing, guarded trade-ins and discounts on routes under
300 km. On practice week `eps-bf-s002`, it earned €887.06 more than Early
Epsilon but missed the delivery minimum. We tried tightening intake only
after the last day’s deliveries showed signs of trouble.

| Strategy on that week | Gross margin | Orders | On time |
| --- | ---: | ---: | ---: |
| Early Epsilon | €6,936.14 | 303 | 92.41% |
| Medium | €7,823.20 | 328 | 89.33% |
| Medium with a 94% trigger | €6,799.00 | 324 | 89.20% |
| Medium with a 95% trigger | €7,558.59 | 323 | 90.09% |

The 95% trigger saved this week by a fraction of a percentage point.
That combination became the first version of Prime.

## Epsilon Prime final pooled confirmation (2026-11-15)

These are the **44%** results used in the [film](../demo-video/README.md).
Each pair compares Prime with Early Epsilon on the same level-8 seed.
Thirteen weeks were held back for confirmation and are included in the 38.

| Weeks | Extra margin per week | Extra orders per week | Weeks ahead | Worst Prime on time |
| --- | ---: | ---: | ---: | ---: |
| All 38 | +€456.04 | +26.87 | 28/38 | 90.09% |
| 13 held back | +€364.65 | +31.46 | 11/13 | 91.17% |

[Scores for all 38 pairs](plans/epsilon/prime-final-results.json) come from
the 05:30 UTC comparison on 15 November. The recorded settings match across
all 76 trace headers. The original comparison counted each policy and seed
once, excluding other thresholds and rules that predicted pickup risk.

We then ran a [separate eight-week comparison](epsilon-prime.md) and
lowered the target to **43%** for round 12 and the final.
