# Gamma results

Measured on level-8 ordinary practice worlds on 14 November 2026. Tuning uses
eight seeds (`gamma-t01` … `gamma-t08`). The original candidate was Beta plus
**guarded long routes**; see [the strategy history](../../PROTOTYPES.md).

The selected Gamma now uses the qualified note/pair/segment configuration in
[recovery results](gamma-recovery-results.md). The tuning and first held-out
sections below describe the original guarded-route candidate.

## Eight tuning weeks

| Model | Margin / week | Weeks ranked | On time, worst / mean | Orders / week |
|---|---|---|---|---|
| Beta | €11,268.68 | 8 of 8 | 92.692% / 96.35% | 244.25 |
| Gamma | €12,500.43 | 8 of 8 | 92.975% / 95.51% | 259.38 |

Gamma gains **€1,231.75/week (+10.93%)**, positive on **8 of 8** paired seeds.
All means include every completed week, including unranked weeks. Orders are
`score.wonOrders`; on-time means are means of weekly shares, not pooled orders.
Beta here is t1's `beta`; t2's `baseline` reproduced its score and ledger to the
cent on all eight seeds. Earlier Beta results used different seeds.

## The first eight unseen weeks

The complete confirmation used eight fresh seeds (`gamma-h01` … `gamma-h08`),
which were not used to choose the guarded 700 km settings. This candidate
**failed qualification**: `gamma-h07` finished below the 90% requirement.

| Model | Seeds played | Margin / week | Weeks ranked | On time, worst / mean | Orders / week |
|---|---|---|---|---|---|
| Beta | 8 of 8 | €9,552.34 | 8 of 8 | 91.705% / 95.27% | 228.75 |
| Guarded 700 km candidate | 8 of 8 | €10,382.78 | 7 of 8 | 89.956% / 94.35% | 246.50 |

Paired gain: €830.44/week; 7 of 8 seeds positive.
The failed week scored 89.956% on time, versus Beta’s 91.705%. Rounding
the candidate to 90.0% hides the failure; the server returned `ranked=false`.

Follow-up checks on that same failed seed also failed with the default brake
(88.889%) and earlier warning thresholds (88.177%). Beta with the brake ranked
at 91.089%, but earned less than unchanged Beta. These targeted follow-ups
are diagnostic tests, not fresh held-out confirmation. Round 6 therefore used
unchanged Beta. This original guarded-700 configuration failed qualification;
the separate recovery report evaluates its replacement.

## What changed after the failed week

We kept Beta for [round 6](beta-results.md#ranking-round-6-level-8).
The revised Gamma checked whether pickup times were realistic and paired
orders only when the driver could reach the second pickup without waiting
more than an hour. It earned €1,585.95 more per week than Beta on eight
screening weeks. We then tested the same settings on
[eight new weeks](gamma-recovery-results.md#confirmation-verdict).

## Note corrections

`gamma_notes:make_gamma_notes` applies parsed readiness, release times, real
pickup/delivery hours and explicit delivery promises to quote slack, stop
windows and fee escalation. `gamma_notes:make_gamma_notes_pairs` combines the
same constraints with the pair policy. Historical Beta remains unchanged.

Dates anchor to request arrival; pickup and delivery clauses have independent
scope. Expired gigs move to a valid later business-day window rather than
removing closing hours. Fee caps follow the last physically feasible pickup.
The offline audit (`python scripts/audit_notes.py <trace> ...`) finds a relevant
constraint for all 39 unique failed-visit orders in the original tuning traces:
27 readiness/release, 11 closed-site, and one manual-licence case. Those traces
also confirm 17 of 93 late-refund orders arrived before the nominal order
deadline, consistent with tighter promises and windows. Parsing coverage does
not prove that every failed visit or late refund is preventable.

The reader uses a bounded Finnish/Swedish/English vocabulary. It does not
translate arbitrary prose or parse every date spelling. Bare word hours one
through seven use the dispatch vocabulary's afternoon convention unless AM/PM
is explicit. After a missed promise, already-won orders can receive physically
valid late rescue windows. No feasible window within the 14-day rescue horizon
is journaled explicitly instead of submitting an invalid stop.

## Roster supply controls

Optional `supply_scale=1` reads the initial captured roster and selects normal
win targets of 29% / 35% / 38% at roster sizes below 710 / below 810 / at least
810. The proposed long-route ceilings are 550 / 700 / 700 km; these only tighten
an explicitly enabled long-route corridor. Hard-brake targets take priority.

`town_caps=1` limits competitive daily intake from a pickup town using
`max(2, floor(0.25 * near30[pickup] + 0.05 * near30[delivery]))`. Supply counts
public driver homes within 30 road km, not current availability. Enable
`town_reserve_pending=1` to count undecided competitive quotes as reservations;
a won-only counter can admit an entire bulk batch before its first outcome.
A separate optional 1.10 opening floor applies when pickup supply is at most four.
Missing or incomplete home/road data disables the affected estimate; roster
reads are never repeated. These controls are neutral by default.

The historical audit does not establish the proposed profit or qualification
gains. All 24 audited Beta baseline weeks ranked, including four with fewer than
700 drivers; sparse pickups accounted for 41 of 228 distinct late-refund orders.
A large roster alone does not establish a profitable market. Live experiments
separated supply scaling from town caps on the three known weak weeks and new
screening seeds. Neither policy was selected; see the recovery report's results.

## What was kept, and why

Beta refuses every route over 500 km. Gamma quotes routes over 500 km and up to
700 km only for `next_day` or `within_3_days`, with at least 24 hours from the
dealer's decision to the last feasible pickup and fewer than three of our long
orders still without a driver. Long gigs open at 1.0 × typical fee, rather than
0.8 ×. The global markup, trust charge, shorter-route fee ramp, trade-in refusal
and starter rescue stay Beta's.

This admits valuable work while limiting its tightest deadlines and backlog.
The guarded 600 km trial gained €930/week on 7 of 8 seeds; guarded 700 km gained
€1,232 on all eight. That was the only change kept in the original candidate.
Only guarded route admission was implemented from the original long-route
proposal; direct offers were not run. A public log of another team reported
poor offer acceptance and no useful margin gain; that outside evidence stopped
the offer proposal. It is a self-report, not our own experiment.

The original guarded-route candidate used `gamma:make_gamma`, with Beta's `win_target_bps=3000`,
`opening_fee_bps=8000`, `max_km=500`, plus `long_max_km=700`. Defaults supply
`long_options="next_day,within_3_days"`, `long_min_slack_minutes=1440`,
`long_open_cap=3`, `long_opening_fee_bps=10000`. At `long_max_km=500`, the
effective dataclass default, Gamma reproduces Beta; omission follows `max_km`.

## Tried and not kept

Each gain is the mean difference against **Beta on the same seeds**, not the
full eight-seed Beta mean when a variant is incomplete. “Positive” counts seeds
with strictly higher margin. Each row is a separate variant, not an ablation of
the final Gamma model. Worst on time and orders/week describe that variant.

| Variant | Seeds | Gain / week | Positive | Worst on time | Ranked | Orders / week | What it showed |
|---|---|---|---|---|---|---|---|
| Plain 600 km, 30% | 8/8 | +€1,117 | 8/8 | 92.57% | 8/8 | 259.2 | More margin, with less service buffer. |
| Plain 600 km, 34% | 8/8 | +€1,440 | 7/8 | 89.55% | 7/8 | 288.1 | More work lost qualification on one week. |
| Plain 600 km, 38% | 8/8 | +€2,115 | 7/8 | 89.80% | 7/8 | 317.5 | More orders still lost qualification. |
| Plain 700 km, 34% | 8/8 | +€1,931 | 7/8 | 86.23% | 7/8 | 297.5 | The longer limit had the worst late tail. |
| Guarded 600 km | 8/8 | +€930 | 7/8 | 92.88% | 8/8 | 254.9 | Positive, but 700 km added more margin. |
| Dealer/place tables, 100% | 8/8 | −€705 | 1/8 | 93.55% | 8/8 | 240.0 | The fixed factors reduced margin. |
| Trust build + guard | 8/8 | −€398 | 2/8 | 93.66% | 8/8 | 248.2 | Discounting early work did not pay back. |
| No trust charge | 8/8 | +€288 | 6/8 | 94.34% | 8/8 | 257.6 | The small gain did not justify changing Beta. |
| Same-day quotes +8% | 8/8 | −€577 | 1/8 | 94.05% | 8/8 | 240.0 | Better service cost margin. |
| Separate distance-band markups | 8/8 | −€357 | 3/8 | 91.74% | 8/8 | 254.2 | More orders did not improve margin. |
| Capacity valve | 8/8 | −€343 | 2/8 | 95.38% | 8/8 | 227.8 | Fewer orders improved service but lost margin. |
| Guarded 700 km, 38%, brake | 6/8 | +€627 | 4/6 | 92.36% | 6/6 | 279.8 | The partial gain trailed the kept rule. |
| Guarded 700 km, 42%, brake | 6/8 | −€91 | 3/6 | 91.67% | 6/6 | 281.7 | Higher volume did not pay. |
| Plain 600 km, 38%, brake | 7/8 | +€1,525 | 5/7 | 92.86% | 7/7 | 288.4 | Promising, but incomplete and below 93% worst. |
| Guarded 700 km, 38%, early brake | 6/8 | −€21 | 3/6 | 92.95% | 6/6 | 263.7 | Earlier braking erased the gain. |
| Stale-gig fee review | 6/8 | −€300 | 1/6 | 93.46% | 6/6 | 242.3 | The alternative fee shape lost margin. |
| Two-car pairs | 5/8 | +€89 | 2/5 | 93.46% | 5/5 | 239.6 | The partial gain was small. |
| Review + pairs | 5/8 | +€188 | 3/5 | 94.25% | 5/5 | 240.0 | The combination added little. |
| Longs + 38% + brake + review + pairs | 5/8 | +€640 | 3/5 | 90.91% | 5/5 | 280.0 | Combining changes left a thin service buffer. |

The plain-limit failures were all on `gamma-t04`: 600 km/34% reached **89.55%**,
600 km/38% **89.80%**, and 700 km/34% **86.23%**. Extra margin does not compensate
for a week below the 90% ranking requirement. No plain 700 km/38% arm was run.

The t3 sweep was **stopped early at 45 of 64 weeks** when the server slowed during
a test final. At write-up the saved file contains 46 completed weeks, one more
than the stop count. Most variants have 5–6 of 8 seeds; plain 600 km/38%/brake has 7.
These are incomplete comparisons, not eight-seed results. The brake adjusts
quotes when service worsens; review changes the fee of a stale unbooked gig;
pairs combine two orders into one gig. None was enabled in the original
guarded-route model. The selected replacement enables corrected pairs alongside
note and segment controls; the tables, trust build and guard, capacity valve,
brake and stale-gig review remain disabled. Their code remains available for
reproducing these experiments. No offers implementation was tested or included.

## What we learned

The weakest tuning week was already below our 93% research target.
The first unseen weeks exposed the cost of that small margin for error.
[The revised Gamma](gamma-recovery-results.md) addressed pickup timing
and pairing before we tested it again.

[Full event notes](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/gamma-results.md)
