# From Alpha to Epsilon

We started with a question about pricing. What should a dealer pay to get
a car from one town to another? By the final we were asking a different
question. Could we afford to win another order?

| Strategy | Main decision | Practice evidence |
| --- | --- | --- |
| [Alpha](#alpha) | Estimate what a driver will cost | [Price tuning](docs/research/alpha-results.md) |
| [Beta](#beta) | Learn from dealer decisions and time driver raises | [Fee schedules](docs/research/beta-results.md) |
| [Gamma](#gamma) | Check notes and pair compatible trips | [Eight new weeks](docs/research/gamma-recovery-results.md) |
| [Delta](#delta) | Take more work by widening pickup windows | [Capacity study](docs/research/delta-results.md) |
| [Epsilon](#epsilon) | Tighten intake when deliveries slip | [Win targets](docs/research/epsilon-prime.md) |

For paired comparisons we ran two strategies on the same level-8 practice
weeks. We used some weeks to choose settings and set others aside to test
those choices. The [public rounds](docs/research/README.md) used different
weeks, so their totals can’t tell us how much a change helped.

## Alpha

[Alpha](models/alpha.py) built quotes from estimated cost. It took the greater
of the reference fee and a distance charge, added travel to the first pickup,
then added a dealer margin and a surcharge inversely proportional to estimated
nearby supply. Quote wins raised that dealer's margin and losses lowered it.
The official starter still controlled driver fees and delivery execution.

Supply estimates used public driver qualifications, visible or recently
observed positions, home towns and estimated time-window feasibility. Internal
reservations avoided reusing a candidate across pending quotes, but could not
confirm hidden driver availability. Alpha often produced identical prices for
options with different list prices. Its quote feedback also differed from the
actual dealer-trust rule, which rewards on-time deliveries rather than wins.

An Optuna TPE search tuned nine coefficients on six fixed seeds. The
[selected configuration](models/alpha.json) averaged about €6,200/week on
those tuning seeds, versus about €1,400 for the hand-chosen proposal, but its
worst week was only 91.2% on time. Driver fees consumed 67% of revenue.
The scarcity term mostly priced scarce work out of the market, while the
starter's fee escalation and failed visits remained costly. We needed control over driver fees as well as prices. See [Alpha results](docs/research/alpha-results.md).

## Beta

[Beta](models/beta.py) replaced the cost formula with each option's list price
multiplied by a learned market markup and dealer trust. The markup started at
1.5, stayed between 1.2 and 2.0, and moved after competitive wins and losses
toward a 30% win target. Trust added 1% per on-time order for that dealer,
capped at 25 orders, with late deliveries halving the count.

Beta also took control of driver pay. Ordinary gigs opened at 80% of the
reference fee and rose through eight fee levels toward 150%, timed around the
last feasible pickup rather than simply the time since posting. The starter's
hourly escalation had made next-day work expensive before drivers could book
it, and traces showed drivers increasingly waiting for raises. Urgent rescue
retained the starter's steep fees.

Admission mattered as much as price. The [selected model](models/beta.json)
required eight hours from the dealer's decision to the last feasible pickup,
declined trade-ins and capped routes at 500 km. Before that cap, one of eight
weeks fell to 86.4% on time. The cap gave up roughly €850/week but restored
qualification on all eight, averaging €10,786/week with 93.9% worst service.
These were selection seeds, and Alpha's reported average used different seeds.

Plate and manual-licence detection removed some execution failures, but dated
readiness notes still caused problems. At competitive levels, Beta declined a job by quoting ten times the list
price. Silence cost dealer goodwill. These quotes could technically win,
so Beta excluded them from its price feedback.

Official round 5 placed Beta 41st of 65 ranked teams at close, with about
€50,541 across five qualified weeks. Its roughly 250 orders/week still trailed
leading teams' volume. See [Beta results](docs/research/beta-results.md).

## Gamma

Gamma first tried reopening routes from 500 to 700 km under stricter admission.
The original candidate gained €830/week against Beta on eight fresh paired
weeks, but qualified on only seven. Its 89.956% worst week failed the 90%
threshold despite rounding to 90.0%. That candidate was rejected, as recorded
in [historical Gamma results](docs/research/gamma-results.md).

The [selected Gamma](models/gamma.json) combined guarded routes with
[note-aware planning](models/gamma_notes.py) and [two-order pairing](models/gamma_pairs.py).
Readiness and relative dates were anchored to request arrival. Pickup and
delivery hours, release times, promises, plates and charging informed quoting,
posting and fee timing. Recurring business hours survived recovery to a later
valid day. The bounded parser still missed some notes.

[Route and segment controls](models/gamma.py) kept the 30% win target. Routes
above 500 km required next-day or three-day options, at least 24 hours of true
pickup slack and fewer than three long orders awaiting drivers. Long singles
opened at 100% of reference fees. Below 45 km, quotes received an 8% discount
and opening fees a 110% floor. Premium cars required ten hours of slack and a
105% opening floor. Overlapping floors combined by maximum.

Pairs reduced driver cost by serving two single-car orders together. Fresh
pairs opened at 72% of summed reference fees. Waiting-car rescue pairs opened
at 78% with a new 60-minute flat period. Pair creation started a new fee clock,
while fallback singles retained their age. The planner checked transfers,
windows, audiences and the driving cap, rejecting second-pickup idle waits
above 60 minutes. Brakes, roster scaling and town caps did not justify selection.

After screening and known-difficult-week diagnostics, a frozen eight-seed fresh
confirmation qualified every week and improved margin in all eight against
Beta. The gain was €2,030.85/week, with 96.95% worst on time and one late or
undelivered order among 148 long-route orders. See [Gamma recovery results](docs/research/gamma-recovery-results.md).

## Delta

Delta's early pricing, lane and learner experiments did not hold on new weeks.
[Early Delta](models/delta-early.json) instead retained Gamma's settings and
added bounded note corrections and rescue-window handling for stranded orders.
It beat Gamma on all eleven previously unseen weeks by €682/week, or
€518/week across 27 paired weeks. Selection occurred after the first seven
of those eleven new weeks, so the whole block was not untouched confirmation.
The repairs were bundled, and the evidence attributed the gain mainly to
rescue handling. See [Delta results](docs/research/delta-results.md).

The next change addressed volume. Early Delta had strong margin per won order,
but won far fewer orders than leading teams. A [capacity audit](docs/research/delta-capacity-levers.md)
found roughly 141 posted gigs expiring unbooked per week, with expiries involved
in 64 of 78 late or undelivered orders. Better prices alone could not fix that
execution bottleneck.

[Delta's dispatcher](models/delta.py) offered stops over the feasible span
instead of one day, rescued overdue private deliveries and extended pair
search to 90 km of transfer and 12 hours of total driving. Capacity improvements
alone barely changed wins because the learner still targeted 30%. The
[selected Delta](models/delta.json) therefore combined them with a 42% win
target. An independently tested EV charging-rule correction lost margin and
remained off.

Against Early Delta on 19 paired weeks, Delta won about 342 orders/week instead
of 257 and gained €1,664/week, with 17 positive weeks and every week qualified.
The eight fresh weeks alone gained €1,389/week, positive in seven. Expired-gig
events fell from roughly 141 to 25/week on the eleven screening weeks. The
tradeoff was service headroom, with mean on time falling from 96.9% to 95.7%
and the worst week reaching 91.1%. Higher win targets flattened margin and
eventually produced unqualified weeks. A backlog brake surrendered margin
without consistently repairing the difficult weeks.

Live operation became a separate engineering requirement. [The final runner](final.py)
and [recovery logic](recovery.py) added checkpoint and receipt-based rebuilding
of learned prices, trust, fee ages and pair state. History replay suppressed
past actions. This addressed restart defects that ordinary practice scores
could not validate, with [recovery evidence](docs/research/final-rejoin-recovery.md)
kept separate from strategy comparisons.

## Epsilon

Epsilon explored how to retain Delta's volume with more service headroom.
[Early Epsilon](models/epsilon-early.json), also preserved as
[epsilon.json](models/epsilon.json), changed only premium minimum slack from
ten to 24 hours. Across 34 paired weeks it gained €123/week against Delta,
positive in 21, with a 91.496% worst week. That cleared official qualification
but narrowly missed the stricter 91.5% research gate. The fresh eight-week
subset gained €291/week. Many projected-lateness and pickup-opportunity brakes improved
some service measures but cost margin or failed difficult weeks. The
[tuning record](docs/research/epsilon-tuning.md) preserves these rejected arms.

[Epsilon Medium](models/epsilon-medium.json) combined re-pairing, guarded
round-trip trade-ins and selective intake expansion. Waiting singles could be
paired again within three hours of first posting with at least eight hours of
pickup slack, and second-pickup idle wait could reach two hours. It allowed five
hours of slack for nonpremium, nonprivate singles up to 150 km, and raised the
long-order cap to five when unbooked backlog was at most twelve. Its quote
factors became 93% below 300 km and 105% above 500 km, with ordinary factors
between those bands. The separate short-route opening-fee threshold stayed
45 km. Its 44% win target sought more work, but a fresh week finished at
89.329% on time. Extra gross margin did not compensate for losing qualification.

[Epsilon Prime](models/epsilon-prime.json) retained that stack and added a
[week-long breaker](models/epsilon_breaker.py). After at least twenty resolved
orders in the trailing 24 world hours, realized service below 95% latched a
more conservative intake policy. It capped the win target at 42%, restored
Gamma's short and long quote factors, and disabled new trade-ins, relaxed
slack and the corridor-cap override. It retained the expanded pairing policy
and existing gigs, including routing for already accepted trades. The selected
breaker used realized service rather than the separate pickup-risk trigger.

The first version of Prime targeted 44%. Across
[38 paired weeks](docs/research/epsilon-tuning.md) it earned €456 more per
week than Early Epsilon and qualified every time. Its weakest week reached
90.09% on time. The later
[eight-seed target comparison](docs/research/plans/epsilon/prime-win-sensitivity-results.json)
favoured 43%, gaining €432/week against 44% with all eight weeks qualified and
91.38% worst service. Those selected stress seeds were not fresh confirmation.
The current manifest and recorded official runs use 43%. Earlier Prime
aggregates describe a different configuration.
[Prime's selection and recovery checks](docs/research/epsilon-prime.md) document
the breaker and its restoration after restart.

## Official outcome

Prime qualified on all five weeks of [round 12](docs/research/epsilon-prime-board-round12.md),
with €69,640.20, 97.25% aggregate on time and 1,779 orders. Its latest saved
standing was 34th of 51 ranked teams, with no explicit round-closed flag.

In the [Spread final](docs/research/final-board.md) on 15 November 2026,
Prime finished 29th of 58 ranked teams with €16,760.47 gross margin, 97.61% on
time and 376 orders. Tenth place earned €19,083.95. The [saved leaderboard](docs/research/final-board-public.json)
records the final scores.
