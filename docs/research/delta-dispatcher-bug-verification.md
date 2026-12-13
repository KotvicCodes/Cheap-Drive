# Three constraints that changed dispatch

We checked three decisions in Early Delta against the
[Spread rules](../challenge.md) and the official starter. The
[Delta factory](../../models/delta.py) lets each change be tested independently.

## Rescuing a late private delivery

Rules, Gigs:

> At a private pickup it must also end inside the slot. At other stops it may
> end after the order's window, so a late car can still be collected and delivered.

The Handbook repeats: "Except at a private pickup, that window may end after
the order's window, so a late car can still go." The rule distinguishes
pickup from delivery; a private delivery's booked slot is not an absolute
upper bound on an explicit posted window. The starter's `stops_for` uses
the **order deadline** for its delivery base, and `without_windows` permits
late deliveries by dropping expired explicit windows.

Rules, Handling cars 5: a private delivery is due 30 minutes after the booked
hour ends. Delivering during that grace period remains on time. Later delivery
incurs the ordinary late refunds in Your account: 10%, 25%, 50% or the whole
price according to lateness. Extending a posted window changes neither the
deadline nor these penalties; the rules specify no separate fine for extending
a private delivery window.

`delta_private_delivery_rescue=1` allows the existing rescue intersection to
relax a private **delivery** end when the strict window is infeasible. It
prefers the original slot, then delivery by the real deadline, before the
existing late rescue horizon. Private pickups never extend. Readiness,
recurring note hours, note weekdays and site calendars still apply. Absolute
note promises can relax only through the existing rescue policy. Orders,
original windows and deadlines are not mutated.

The earlier private-delivery integrity finding in `delta-results.md` and the
B4 contract interpreted the booked delivery end too strictly. The official
rule explicitly permits the extension. Saved Gamma controls also show **13
such postings across five orders accepted by the server**, including extensions
past the order deadline. This is direct recorded acceptance, not a new probe.

In the eleven saved Delta (`rescue-notes`) weeks, all **three**
`gamma_note_no_window` diagnostics concern private deliveries. Rechecking
their saved order, note facts and clock with `Retry()` reproduces no route;
changing only this switch yields a route in all three. These are distinct
orders. Diagnostics do not retain retry flags, so this is a bounded window
recheck rather than full counterfactual simulation.

## Showing a driver the full pickup window

Rules, Gigs: a stop without an explicit window uses the order's window and
deadline, cut to stated site hours; drivers plan visits when the stated hours
show the site open. There is no requirement to restrict all stops to their
first feasible day. The SDK starter's `stops_for` says:

> A stop has its own window only when the note or the retry makes it narrower.
> Without one, the world plans the pickup in the order's window and the delivery
> by the deadline.

`GammaNotesMixin._post_windows` calls `visit_window`, which returns only one
day's intersection, for every stop. Both Delta's existing rescue path and its
ordinary path consequently turn multi-day order windows into first-day posts
even with no restrictive note. Beta inherits the starter's posting behavior.

`delta_wide_windows=1` posts the widest representable span starting at the
first feasible visit. Stated opening hours can create overnight/weekend gaps
inside that span because the server enforces them. Note-only recurring
restrictions cannot: the span ends before any stated-open minute forbidden
by parsed note hours or weekdays. A single API interval cannot represent those
holes. The code retains readiness, release times, retry floors, plates,
charging time, sequential-leg repositioning, place ends, private slots and
order/note deadlines. Already impossible promises retain the prior rescue
policy; this switch does not itself relax their absolute ends. The independent
private-delivery switch still controls the repaired private rescue path.

The eleven Delta weeks contain **2,684 widenable pickup postings**, representing
**1,577 distinct legs**. Of those postings, **2,280** belong to `next_day`
orders (**1,395 distinct orders**). There are 1,549 captured `gig_expired`
events; **556** occur one minute after the posted end of a pickup that can
be widened under strict order/place/note bounds. Those are associated events,
not a claim that the new policy would prevent all 556 expirations. Other
windows, booking decisions and future driver availability remain relevant.

The counts compare each saved posted pickup floor with the widest strict
pickup/delivery bounds using that posting's charging flag and map duration.
They do not attribute economic outcomes. No saved Beta cohort was supplied,
so the claim of *more expirations than Beta* is unverified. An offline pair
fixture confirms that the narrow windows can reject a pair which the wider
windows make feasible; the number of newly feasible real pairs is unmeasured.

## When to allow charging time

Rules, Handling cars 3:

> An electric car below 30% charge on a route over 200 km needs a charging stop.
> Without one, the car arrives 90 minutes late, and the fine is €100.

Rules, Gigs specifies `withCharging` plans a **40-minute** stop. The Handbook's
driver cost description includes charging among the extras in a driver's
private cost; it specifies no fixed charging surcharge. Omitting required
charging is a delivery delay/fine, rather than a posting rejection according
to the documented behavior. No live missing-charge experiment was performed.

Both Gamma's `_needs_charging` and the official starter check low battery
without the distance threshold. `delta_ev_rule=1` retains that battery check
and additionally requires the leg's pickup-to-delivery **map road km > 200**.
At exactly 200 km it does not charge. It changes posting flags, forward timing,
latest pickup/slack and pair feasibility through the existing method hook.
Long low-charge routes still include the 40 minutes.

The eleven Delta weeks contain **127 unnecessary charging pickup postings**
across **54 distinct legs**, among 182 low-charge EV pickup postings. Repeated
posts of a leg are counted separately as postings; this is not a count of
127 charging stops actually performed or fees paid.

## What we kept

The audit used eleven Early Delta weeks, `delta-f1-s01` through `s11`.
We matched each action to its batch result and counted events once by
sequence number. The later [paired comparison](delta-results.md) kept
wider windows and private delivery rescue. The EV change stayed off.

[Full event notes](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-dispatcher-bug-verification.md)
