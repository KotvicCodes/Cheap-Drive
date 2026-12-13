# Cheap-Drive

![1st place, Codex Award at HackJunction 2026](docs/readme/codex-award.png)

**Cheap-Drive won first place in the Codex Award at HackJunction 2026.**
We built it as **Guardians of the Moonlight** for Bahn’s Spread challenge.
It’s a Python dispatcher that quotes car deliveries across Finland, hires
drivers and decides when two cars can share a trip.

[Watch the 72-second film](https://kotviccodes.github.io/Cheap-Drive/video/) ·
[Explore a practice week](https://kotviccodes.github.io/Cheap-Drive/) ·
[Read the slides (PDF)](presentations/Cheap-Drive-from-Alpha-to-Epsilon.pdf)

## The cost of one late car

In Spread, you keep the difference between what dealers pay and what it costs
to deliver their cars. Finish below **90% on time** and the whole week
drops out of the rankings.

Our first attempt at longer routes earned an extra €830 a week in practice.
Then we got a week with **89.96%** on time. At one decimal place, that rounds
to 90.0%. The scoring rule used the full number.

We started reading pickup instructions before quoting and looking for pairs
of cars one driver could deliver in sequence. On eight new weeks, the revised
[Gamma strategy](docs/research/gamma-recovery-results.md) qualified every
time and beat Beta by an average of **€2,031 per week**.

The last version, [Epsilon Prime](docs/research/epsilon-prime.md), also knew
when to take less work. If fewer than 95% of recent orders arrived on time,
it got pickier about new requests for the rest of the week.

## The Spread final

On 15 November, Epsilon Prime delivered all 376 orders. Nine arrived late.
That put us **29th of 58 ranked teams** on the
[Spread leaderboard](docs/research/final-board.md), with **97.61% on time**
and **€16,760.47** in simulated gross margin.

## Explore the project

| Start with | What you’ll find |
| --- | --- |
| [Challenge rules](docs/challenge.md) | How dealers choose a quote and drivers choose a job |
| [Alpha to Epsilon](PROTOTYPES.md) | Five strategies, the experiments behind them and what failed |
| [Research archive](docs/research/README.md) | Paired comparisons, round results and incident reports |
| [Week report](docs/screenshots/README.md) | How to trace a late delivery back to the original request |
| [Offline guide](docs/reference.md) | How to read saved runs, use the demo and run tests |

The event simulator is offline. The film, slides and published report need
no team key. With an existing copy of the official Python kit, you can also
run a synthetic delivery locally and open the resulting HTML file.

```sh
python dispatch.py --demo --log runs/demo.jsonl
python week_report.py runs/demo.jsonl --output runs/demo.html
```

The demo uses fixed prices. To follow the final strategy in code, start with
[its settings](models/epsilon-prime.json), then see how
[the dispatcher is assembled](models/delta.py) and
[when it cuts intake](models/epsilon_breaker.py).
