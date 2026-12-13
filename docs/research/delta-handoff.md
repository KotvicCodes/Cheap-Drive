# What Gamma missed in dealer notes

[Gamma](gamma-recovery-results.md) still had 22 failed visits on 11 orders
in its eight confirmation weeks. A parser could find a perfectly valid clock
and attach it to the wrong day or to the wrong end of a pickup window.

## Remaining note cases

| Example | Meaning | Risk |
| --- | --- | --- |
| `huoomenna`, `Friay` | Tomorrow, Friday | Using the right hour on the wrong day |
| `aikaisiintaan` | At the earliest | Arriving before the car is ready |
| `Klo … jälkeen ei enää luovutuksia` | No more pickups after this time | Reading a closing time as a release time |

[Early Delta](../../models/delta.py) corrected these specific spellings and
the Finnish closing clause. More aggressive matching risked interpreting
ordinary prose or access codes as dates and times. A separate
[offline benchmark](gemini-notes.md) explored how to check a second parser.

[What changed in Delta](delta-results.md) ·
[Parser tests](../../tests/test_notes.py) ·
[Full event notes](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/delta-handoff.md)
