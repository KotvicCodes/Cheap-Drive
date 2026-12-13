# Round 11 with Early Epsilon

15 November 2026, 03:00 Helsinki · Level 8 · [Model settings](../../models/epsilon-early.json)

Guardians of the Moonlight placed **32 / 48** at close. The charts show **28 / 44** while the round was open.

We raised the minimum pickup slack for premium cars from ten hours to 24. The controller selected revision `1dc923a` at 05:00 Helsinki, two hours after the round opened.

## Five qualifying weeks

| Early Epsilon run | Gross margin | On time | Orders won |
| --- | ---: | ---: | ---: |
| 1 | €13,985.11 | 96.45% | 310 |
| 2 | €12,122.31 | 97.12% | 313 |
| 3 | €9,229.95 | 93.63% | 314 |
| 4 | €19,254.35 | 95.77% | 378 |
| 5 | €14,709.62 | 96.28% | 349 |
| **Total** | **€69,301.34** | **95.85%** | **1664** |

The total on-time share counts orders across all five weeks. Each week
had to clear 90% on its own.

[Margins by team](../screenshots/round11-totals.svg) ·
[Week by week](../screenshots/round11-runs.svg) ·
[Leaders](../screenshots/leaderboard-round11.png) ·
[Our row](../screenshots/leaderboard-round11-team.png)

## Closed-round update

The [next feed](round12-board-public.json) recorded the closing rank in `previous`. The score stayed the same.

## Previous rounds

The same feed recorded the closing rank for [round 10](delta-board-round10.md) as **38 / 58**.

[Capture times](../screenshots/README.md#retrieval-and-capture-times) · [All rounds](README.md)

<details>
<summary>Rebuild the charts offline</summary>

From the repository root, with Matplotlib installed, run this Python snippet.
It reuses the round-9 renderer with the frozen inputs below and writes only the
two round-11 SVGs.

```python
from pathlib import Path

path = Path("tests/make_round9_charts.py").resolve()
source = path.read_text()
for old, new in [
    ('round9', 'round11'), ('round-9', 'round-11'), ('Round 9', 'Round 11'),
    ('Saturday 21:00', 'Sunday 03:00'), ('Delta', 'Early Epsilon'),
    ('Juhus', 'Seekers'), ('#31', '#28'),
]:
    source = source.replace(old, new)
values = {'STAMP': '2026-11-15 03:16:23.416 UTC',
 'RANK': 28,
 'RANKED_TEAMS': 44,
 'TOTALS': [(1, 'Seekers', 8528254),
            (2, 'No Empty Miles', 8352397),
            (3, 'blip_blip_2', 8334193),
            (4, 'klmisbest', 7927721),
            (5, "Elysa's Secret", 7884325),
            (6, 'HackandSeek', 7816061),
            (7, 'iliada', 7765564),
            (8, 'Granmamas Belotas', 7711938),
            (9, 'eth', 7688439),
            (10, 'Upsala', 7687281),
            (26, 'pfjfjfjfj', 6980012),
            (27, 'Odyssey', 6978613),
            (28, 'Guardians of the Moonlight', 6930134),
            (29, 'Bob the builders', 6913844),
            (30, 'katalyst', 6886701),
            (None, 'House best', 5612821)],
 'OUR_RUNS': [(1, 1398511, 0.964516129032258, 310),
              (2, 1212231, 0.9712460063897763, 313),
              (3, 922995, 0.9363057324840764, 314),
              (4, 1925435, 0.9576719576719577, 378),
              (5, 1470962, 0.9627507163323782, 349)],
 'LEADER_RUNS': [(1, 1815555, 0.9722863741339491, 433),
                 (2, 1559258, 0.9811827956989247, 372),
                 (3, 1252034, 0.9792899408284024, 338),
                 (4, 2092032, 0.952808988764045, 445),
                 (5, 1809375, 0.9619952494061758, 421)]}
start = source.index("STAMP = ")
end = source.index("BLUE, GREY, HOUSE, INK = ")
source = source[:start] + "".join(
    f"{key} = {value!r}\n" for key, value in values.items()
) + source[end:]
source = source.replace("frameon=False, ncol=2, fontsize=9",
                        "frameon=False, ncol=1, fontsize=9")
source = source.replace("all five candidate runs qualified", "all five runs qualified")
exec(compile(source, str(path), "exec"), {"__file__": str(path), "__name__": "__main__"})
```

</details>
