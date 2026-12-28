# Cheap-Drive

![1st place, Codex Award at HackJunction 2026](docs/readme/codex-award.png)

Cheap-Drive won the **Codex Award** at HackJunction 2026. Our team,
**Guardians of the Moonlight**, built it for Bahn’s Spread challenge.

Cheap-Drive is a Python dispatcher for a simulated car delivery business
in Finland. It quotes dealers, hires drivers and works out when one driver
can deliver two cars in sequence.

[![Animated film preview showing the Finnish routes, dispatch decisions and results from Alpha to Epsilon](docs/readme/film-preview.gif)](https://kotviccodes.github.io/Cheap-Drive/video/)

[Watch the 72-second film](https://kotviccodes.github.io/Cheap-Drive/video/) ·
[Explore the report](https://kotviccodes.github.io/Cheap-Drive/) ·
[Read the slides (PDF)](presentations/Cheap-Drive-from-Alpha-to-Epsilon.pdf)

## The cost of one late car

In Spread, you keep the difference between what dealers pay and what it costs
to deliver their cars. Finish below **90% on time** and the whole week
drops out of the rankings.

We let Gamma bid on routes up to 700 km, up from Beta’s 500 km limit.
That change earned an extra €830 a week on average. But on [one of the
eight test weeks](docs/research/gamma-results.md), only **206 of 229 orders**
arrived on time. That’s 89.96%. One more on-time delivery would have
saved the week.

We changed how Gamma read pickup instructions and matched cars into pairs.
On [eight new weeks](docs/research/gamma-recovery-results.md), it qualified
every time and earned **€2,031 more per week** than Beta.

The final strategy, [Epsilon Prime](docs/research/epsilon-prime.md), also
watched the last 24 hours of deliveries. If fewer than 95% were on time
after at least 20 orders, it took on less work for the rest of the week.

[![Average practice margin by model, from €4,500 a week for Alpha to €12,700 for Epsilon](docs/readme/model-ladder.svg)](PROTOTYPES.md)

Why did Delta earn more on average? The chart includes trial versions,
even those we discarded. We chose [Epsilon Prime](docs/research/epsilon-tuning.md)
by comparing strategies on the same weeks.

## The Spread final

On 15 November, Epsilon Prime delivered all 376 orders. Nine arrived late.
That put us **29th of 58 ranked teams** on the
[Spread leaderboard](docs/research/final-board.md), with **97.61% on time**
and **€16,760.47** in simulated gross margin.

## Inside a week

[![Delta’s week report showing the running balance, daily revenue and driver costs for 374 orders](docs/demo-video/assets/live-demo-overview.png)](https://kotviccodes.github.io/Cheap-Drive/)

This is Delta’s [fourth week in round 9](docs/research/delta-board-round9.md).
In the [interactive report](https://kotviccodes.github.io/Cheap-Drive/),
open an order to see what the dealer asked for, when a driver took the
job and how much the trip earned.

## Explore the project

| Start with | What you’ll find |
| --- | --- |
| [Challenge rules](docs/challenge.md) | How dealers choose a quote and drivers choose a job |
| [Alpha to Epsilon](PROTOTYPES.md) | Five strategies, the experiments behind them and what failed |
| [Research archive](docs/research/README.md) | Paired comparisons, round results and incident reports |
| [Week report](docs/screenshots/README.md) | Order histories, pickup windows and the ledger |
| [Offline guide](docs/reference.md) | How to read saved runs, use the demo and run tests |

[Film preview and captions](docs/demo-video/README.md) ·
[Slide notes and charts](presentations/README.md) ·
[Code map](docs/reference.md#where-the-code-lives)

## Try it yourself

All you need is Python 3.9 or newer. There is nothing to install.

```sh
git clone https://github.com/KotvicCodes/Cheap-Drive.git
cd Cheap-Drive
python3 demo.py
```

The demo follows one synthetic car from quote to payment, then writes a week
report you can open in your browser. The default prices lose €50. See if you
can make the trip pay:

```sh
python3 demo.py --dealer-price 400 --driver-fee 175
```

The Spread simulator went offline after the hackathon, so new full weeks
can’t be played. The [offline guide](docs/reference.md) covers what still runs.

The demo uses fixed prices. To follow the final strategy in code, start with
[its settings](models/epsilon-prime.json), then see how
[the dispatcher is assembled](models/delta.py) and
[when it cuts intake](models/epsilon_breaker.py).
