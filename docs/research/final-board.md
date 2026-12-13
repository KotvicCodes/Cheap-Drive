# The Spread final

Guardians of the Moonlight finished **29th of 58 ranked teams** in the Spread final on **15 November 2026**. [Epsilon Prime](../../models/epsilon-prime.json), using a 43% win target, earned **€16,760.47 gross margin**, won **376 orders** and delivered **97.61% on time**, with none undelivered. All money in this record is simulated.

![Final standings with our team at rank 29](../screenshots/final-totals.svg)

## Result and timing

The [frozen public feed](final-board-public.json) was retrieved at **2026-11-15 07:55:28.929 UTC** from [`/v1/leaderboard`](https://spread.bahnexpress.com/v1/leaderboard), the source used by the [public leaderboard](https://spread.bahnexpress.com/leaderboard). It reports an ended final starting at **07:00 UTC / 09:00 Helsinki**. Its wall-clock end is **07:34:18 UTC / 09:34:18 Helsinki**, giving a scheduled duration of 34 minutes 18 seconds.

Organisers moved the final from 08:00 to 09:00 Helsinki. Of 236 listed
teams, 58 received a public rank.

| Rank | Team | Gross margin |
| --- | --- | ---: |
| 1 | Juhus | €22,930.87 |
| 2 | blib_blib | €21,744.80 |
| 3 | Progresful | €21,111.65 |
| 4 | Seekers | €19,974.72 |
| 5 | MathNet1 | €19,965.41 |
| 6 | DaVinci’s Night Shift | €19,918.93 |
| 7 | pelaaja juhlii | €19,863.03 |
| 8 | source-exp | €19,573.97 |
| 9 | Team Moonshot | €19,366.40 |
| 10 | Evil Club | €19,083.95 |
| 27 | car | €16,955.22 |
| 28 | Dz-dealer | €16,780.32 |
| **29** | **Guardians of the Moonlight** | **€16,760.47** |
| 30 | alignas | €16,526.15 |
| 31 | one boy | €16,241.42 |

We finished **€6,170.40 behind Juhus** and **€2,323.48 behind tenth-place Evil Club**. They won 474 and 443 orders respectively.

## Earlier events

The [overnight event](surprise-final-postmortem.md) started at 23:00 UTC on 14 November. We joined late with Delta and finished 38th of 41, earning €2,374.14. That was a separate scored event, not the 29th-place final documented here. Its original audit could not establish whether organisers intended it as a test or the deciding final. The later final feed records a different start and result.

[Ranking round 12](epsilon-prime-board-round12.md) also used Epsilon Prime and showed 34th of 51 at retrieval. It covered five secret weeks, while the final covered one. Different events are not a controlled comparison of model performance.

## Model and local provenance

The saved trace and checkpoint identify Epsilon Prime with the same full settings as [the model file](../../models/epsilon-prime.json). Key settings include `win_target_bps=4300`, `premium_min_slack_minutes=1440` and a service breaker at 95% over 1,440 simulated minutes. Breaker risk orders and pairing restoration are both zero. The trace uses the compatible `delta:make_delta` alias for the file's `models.delta:make_delta` factory.

The trace’s final score agrees with all seven public score fields. It does
not record the source revision, so the exact runtime commit remains unknown.

| Inspected file | SHA-256 |
| --- | --- |
| Trace | `a08e4f9b0dc5e6d4045b7027cdaac656d45db4cd0202a73713d46b110b135584` |
| Checkpoint | `b1305bc8f1990ed7b025a45be76dcb97a13b9f65b81b7358ede846924503ffc2` |
| Model | `3c993472b9f4ab568b9499c11fc7503ec0d6147a76c23aa54e3c5acfa6c1dba0` |

[Leaders](../screenshots/final-leaders.png) ·
[Our row](../screenshots/final-team.png) ·
[Gallery and capture times](../screenshots/README.md)

## Rebuild the charts offline

The retained recipe below runs from the repository root with Matplotlib 3.11.2. It reads the frozen final and round-12 JSON plus the existing round-9 renderer, then writes `final-totals.svg`, `round12-totals.svg` and `round12-runs.svg`. It makes no network requests.

<details>
<summary>Offline chart recipe</summary>

```python
import json, runpy
from pathlib import Path
from matplotlib.ticker import MultipleLocator

root = Path.cwd()
renderer = root / 'tests/make_round9_charts.py'
base = renderer.read_text()
public_final = json.loads((root / 'docs/research/final-board-public.json').read_text())
public_round = json.loads((root / 'docs/research/round12-board-public.json').read_text())
slug = 'guardians-of-the-moonlight'

def selected(teams):
    us = next(t for t in teams if t['team'] == slug)
    return [(t['rank'], t['name'], t['marginCents']) for t in teams
            if (t['rank'] is not None and (t['rank'] <= 10 or abs(t['rank'] - us['rank']) <= 2))
            or t['name'] == 'House best']

for event, public, board, title, subtitle, note, tick in [
    ('final', public_final, public_final['data'],
     'Final: Epsilon Prime on the official leaderboard',
     'Sunday 09:00 Helsinki · rank 29 of 58 · 2026-11-15 07:55:28.929 UTC · ended',
     'Top ten and our neighbours; no House best entry is published in the final feed.', 5000),
    ('round12', public_round, public_round['data']['current'],
     'Round 12: Epsilon Prime on the official leaderboard',
     'Level 8 · Sunday 06:00 Helsinki · rank 34 of 51 · 2026-11-15 07:55:28.783 UTC',
     'Public snapshot; the ranking feed publishes no round-closed flag.', 25000),
]:
    source = base.replace('cheap-drive-round9', 'cheap-drive-' + event)
    source = source.replace('round9-totals.svg', event + '-totals.svg')
    source = source.replace('Round 9: Delta on the official leaderboard', title)
    source = source.replace('f"Level 8 · Saturday 21:00 · rank {RANK} of {RANKED_TEAMS} · {STAMP} · round open"', repr(subtitle))
    source = source.replace('fig.subplots_adjust(left=0.32, right=0.99, bottom=0.12, top=0.87)',
                            'fig.subplots_adjust(left=0.32, right=0.99, bottom=0.12, top=0.85)')
    source = source.replace('    fig.savefig(OUT / "' + event + '-totals.svg",',
                            '    fig.text(0.025, 0.897, ' + repr(note) + ', fontsize=9)\n    fig.savefig(OUT / "' + event + '-totals.svg",')
    source = source.replace('Round still open at retrieval.', note)
    source = source.replace('25000))', str(tick) + '))')
    if event == 'final':
        source = source.replace('Total gross margin across five secret weeks', 'Gross margin in the final secret week')
        source = source.replace('Official leaderboard snapshot; top ten, our neighbours and House best. ',
                                'Ended final leaderboard; top ten and our neighbours. No House best is published. ')
    namespace = {'__file__': str(renderer), '__name__': 'offline_evidence'}
    exec(compile(source, str(renderer), 'exec'), namespace)
    us = next(t for t in board['teams'] if t['team'] == slug)
    namespace.update(TOTALS=selected(board['teams']), RANK=us['rank'],
                     RANKED_TEAMS=sum(t['rank'] is not None for t in board['teams']))
    namespace['style']()
    namespace['totals_chart']()

# Reuse the established run-chart renderer and its exact-cent labels.
source = base
for old, new in [('round9', 'round12'), ('round-9', 'round-12'),
                 ('Round 9', 'Round 12'), ('Saturday 21:00', 'Sunday 06:00 Helsinki'),
                 ('Delta', 'Epsilon Prime'), ('#31', '#34')]:
    source = source.replace(old, new)
source = source.replace('round open', 'public snapshot')
source = source.replace('all five candidate runs qualified', 'all five runs qualified')
source = source.replace('frameon=False, ncol=2, fontsize=9', 'frameon=False, ncol=1, fontsize=9')
# Put the long retrieval timestamp on its own line.
source = source.replace('f"Level 8 · Sunday 06:00 Helsinki · all five runs qualified · {STAMP} · public snapshot"',
                        '"Level 8 · Sunday 06:00 Helsinki · all five runs qualified"')
source = source.replace('    fig.savefig(OUT / "round12-runs.svg",',
                        '    fig.text(0.55, 0.91, "2026-11-15 07:55:28.783 UTC", fontsize=9)\n    fig.savefig(OUT / "round12-runs.svg",')
ns = {'__file__': str(renderer), '__name__': 'offline_evidence'}
exec(compile(source, str(renderer), 'exec'), ns)
r = public_round['data']['current']
us = next(t for t in r['teams'] if t['team'] == slug)
leader = next(t for t in r['teams'] if t['rank'] == 1)
as_runs = lambda team: [(x['run'], x['marginCents'], x['onTimeShare'], x['wonOrders']) for x in team['runs']]
ns.update(OUR_RUNS=as_runs(us), LEADER_RUNS=as_runs(leader))
ns['style']()
ns['runs_chart']()
for name in ['final-totals.svg', 'round12-totals.svg', 'round12-runs.svg']:
    p = root / 'docs/screenshots' / name
    p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines()) + '\n')
    print(p.relative_to(root))
```

</details>
