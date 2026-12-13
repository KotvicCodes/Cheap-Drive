# Running Cheap-Drive offline

The Spread event service is offline. Run local commands from the repository
root. The [published report](https://kotviccodes.github.io/Cheap-Drive/)
and [saved screenshots](screenshots/README.md) show the results without
requiring a Python installation.

## What works offline

| Task | Requirements | Contacts the event server |
| --- | --- | --- |
| Generate or open a saved week's HTML report | Python 3.9+ for generation, a browser for viewing | No |
| Run the scripted demo and unit tests | Python environment with the pinned official kit installed | No |
| Rebuild a comparison's Markdown | Installed kit and saved `results.json` | No |
| Run practice, sweeps, rankings or a final rehearsal | Installed kit, team key and working event service | Yes |

## Setup

**If you already have a working environment, keep it.** The original
[`setup.sh`](../scripts/setup.sh) downloads the kit from the event host.
That URL has returned content that fails the checksum in
[requirements.txt](../requirements.txt). Keep the pinned checksum.

If you saved the original wheel, place it under the ignored `runs/`
directory. These commands use Python 3.9+ and pip 22.3+ to create an
isolated environment and verify the wheel offline. Use a fresh environment
directory if `.venv` already exists.

```bash
python3 -m venv --without-pip .venv
wheel="file://$PWD/runs/spread-0.1.0-py3-none-any.whl"
hash=74f93ba5acd17edc17e484bb5ad5a6a200689587461374eb2b13f8af5a214b1c
python3 -m pip --python .venv install --no-index --no-deps "$wheel#sha256=$hash"
source .venv/bin/activate
```

The kit is not bundled. If you have a plain JSONL journal, you can skip
installation and [build a report](#analyze-an-existing-week-offline)
with Python’s standard library.

### Scripted demo and fixed-price baseline

```bash
python dispatch.py --demo --log runs/demo.jsonl
python week_report.py runs/demo.jsonl --output runs/demo.html
```

Open `runs/demo.html` in a browser. The demo posts a €150 job for a €100
order. It delivers the car on time and loses €50. To try a different fee,
run `python dispatch.py --demo --dealer-price 400 --driver-fee 175`.

`dispatch.py` runs the pre-Alpha fixed-price baseline. By default it quotes
€100 per order for every delivery option and pays €150 per car. A combined
two-car trade-in pays €300, or €150 for each separately posted car. Amounts are
configurable euros with at most two decimal places. Fees stay constant after
deadline warnings. This baseline reuses the official starter's windows, retry,
expiry, trade-in handling and limited note parser. It has no adaptive pricing,
capacity policy or direct offers. It is not Epsilon Prime, the final strategy.

## Analyze an existing week offline

This path needs only Python's standard library, even without the official kit.

```bash
python week_report.py runs/my-run.jsonl
python week_report.py runs/my-run.jsonl --output runs/my-week.html
```

The first command creates HTML alongside its input. Use a fresh output for each
command because existing reports are never overwritten. Open the HTML directly
in a browser. It needs no server, key, CDN, map tiles, telemetry or internet.
Keep the root `VERSION` file because the generator reads it at import time and
shows its version in the report. That version is separate from model names.

The input must be plain JSONL. Final and sweep traces often end in `.jsonl.gz`,
so decompress a private copy to a fresh `.jsonl` before using this tool.

### Reading the report

The report covers finances, requests and quotes, original notes and options,
order legs and windows, gigs and fee changes, drivers, incidents and the ledger.
Entity links open histories in a side drawer with back navigation. Tables support
sorting, pagination, text and entity filters, world-day and clock ranges, and
exports of every filtered row across pages. Clock ranges can cross midnight.
Entity filters match any captured activity, and days beyond Sunday stay distinct.

Overview charts always cover the full source. They show cumulative ledger totals,
daily money flows, recorded scores and a request-arrival heatmap. Selecting a day
or hour opens matching rows. Filter chips and day distributions help narrow large
weeks. Press `/` to search. Theme selection stays in the browser.
[Report screenshots](screenshots/README.md) show the views.

### Source, confidence and money

The HTML embeds the **complete original source byte for byte**, its SHA-256,
an exact source download and analysis JSON retaining unknown fields. Invalid
UTF-8, malformed or partial lines, blank lines and duplicate object keys remain
inspectable by byte range. Displayed replacement characters do not alter the
binary download. Credential-shaped input is refused rather than silently edited.
Keep the original privately and deliberately prepare a sanitized copy if needed.

Older event journals and newer batch captures are supported. Exact duplicate
sequences count once in derived views while their raw copies remain. Conflicting
sequences are shown and excluded from derived totals. Gaps, malformed records,
pending action intents and missing observations lower confidence. A matching
ledger or a final score alone cannot prove a complete week. An end snapshot must
reach `endsAt`. Missing map, roster or reveal stays unavailable, and absent quote
records mean unknown unless a reveal confirms no quote.

Reconciliation compares signed ledger totals with recorded margin and revenue.
Posted and booked fees are not additional charges. Order net includes only ledger
lines naming that order. Shared gig costs and unattributed costs stay separate.
Gig totals may overlap order totals, so do not add them together. Reliability and
qualification come from recorded scores rather than estimates from partial data.

**Reports and downloads are private run data**, including the full source.
Keep them under ignored `runs/` and share deliberately. Do not commit real traces
or generated private reports.

## Where the code lives

| Question | Entry points |
| --- | --- |
| How does a strategy get loaded? | [Model loader](../compare.py), [factory names](../models/__init__.py), [final settings](../models/epsilon-prime.json) |
| How does a request become a trip? | [Event loop](../dispatch.py), [dealer notes](../models/notes.py), [pair planner](../models/gamma_pairs.py) |
| What happens after a disconnect? | [Live runner](../final.py), [journal](../capture.py), [recovery](../recovery.py) |
| How can I inspect a saved week? | [HTML generator](../week_report.py), [report templates](../report_assets/), [offline replay](../scripts/replay_dispatch.py) |
| How were experiments compared? | [Parameter sweeps](../scripts/sweep.py), [capacity counts](../scripts/capacity_funnel.py), [pair search](../scripts/pair_opportunities.py) |

The [multi-week demo builder](../scripts/build_demo.py) depends on the
team’s private archive layout. Use `week_report.py` for a local journal.

## Checks

The main suite runs offline after installing the kit.

```bash
python -m unittest discover -s tests -v
```

Coverage includes dispatch and model behavior, capture ordering, lost responses,
recovery, comparison pairing/resume, exact source retention, malformed and partial
records, duplicate/conflicting sequences, shared costs, incomplete runs,
credential refusal and script injection. Synthetic tests do not establish
simulator performance.

Optional browser checks use synthetic reports to exercise controls, histories,
filters, charts, sorting, pagination, exports, themes, captured maps, XSS protection
and mobile overflow. Installation downloads Playwright and Chromium.

Open a fresh shell in the repository root. The [offline setup](#setup)
creates `.venv` without pip, so use the same system pip to install Playwright
into it. If you chose another environment directory, substitute it below.

```bash
mkdir -p .cache/tmp .cache/pip
export TMPDIR="$PWD/.cache/tmp"
export PIP_CACHE_DIR="$PWD/.cache/pip"
export PLAYWRIGHT_BROWSERS_PATH="$PWD/.cache/browsers"
python3 -m pip --python .venv install -r requirements-dev.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python tests/check_browser.py
```

To also check a privately held completed level-4 trace, run
`.venv/bin/python tests/check_browser.py --real-trace runs/my-completed-level-4.jsonl`.
No browser check starts a server or simulator world. Synthetic fixtures go under
ignored `.cache/`. `tests/make_browser_fixture.py` can generate one separately,
and `tests/browser_checks.js` and `tests/real_browser_checks.js` hold the browser
assertions. Never commit the optional real-data report.

## Historical server operations

The commands in the following sections document the original workflow.
Creating or advancing a world required the event service. The
[offline checks](#checks) use synthetic worlds.

### Credentials

During the event, teams registered at the [join page](https://spread.bahnexpress.com/join).
The app reads `SPREAD_KEY` and optional `SPREAD_URL` from the environment. The
server defaults to `https://spread.bahnexpress.com`. It does not load `.env`
automatically. To use the ignored local configuration, copy `.env.example` to
`.env`, fill it in privately, then load it in Bash without shell tracing.

```bash
set -a
source .env
set +a
```

Keep keys outside Git and model JSON. GitHub Actions secrets apply to workflows,
not local terminals. Run logs can contain sensitive notes and identifiers even
when credential fields are redacted.

### One practice week

```bash
python dispatch.py --level 4 --seed cheap-drive-1
python dispatch.py --level 4 --seed cheap-drive-1 --dealer-price 350 --driver-fee 180
```

Each invocation creates ordinary practice, never a ranking run or final. Level 4
is the default because dealer quotes compete on price. At levels 1–3 every quote
wins at the first option's list price, hiding the effect of price changes.
`--level 8` adds scarcity and constraints the fixed baseline does not handle well.

Completed worlds remain inspectable and free their active-world slots. Errors
and Ctrl-C preserve failed practice worlds by default, possibly holding a slot.
`--delete-on-error` opts into deleting only this invocation's failed practice
worlds. Inspect before manual cleanup. A lost create response can leave a world
whose ID the process never received.

### Inspect a capture

Terminal output shows quotes, fees, bookings, delivery events and scores.
JSONL traces go under `runs/`. `--log runs/my-run.jsonl` selects a fresh path
without overwriting an existing file. API money is integer cents and simulation
time is integer world minutes.

| Record | What it preserves |
| --- | --- |
| `run` | World, seed, level and configuration, with `mode=demo` for synthetic data |
| `snapshot` | Initial and end state, including `endsAt` when available |
| `map`, `roster`, `reveal` | Returned data when available, otherwise sanitized capability records |
| `action_intent` | Batch ID, time, method, parameters and actions before mutation |
| `advance_batch`, `act_result` | SDK returns before model processing |
| `daily_score`, `score`, `run_end` | Score observations and loop endpoint |

Capture wraps the pinned SDK, including sends inside the starter. Action calls
contain at most 50 actions and each return is saved separately. Practice journals
flush and fsync intents before calls and responses before processing. Final
journals flush at those boundaries but fsync in a background worker to keep
storage waits off the quote path. A host or power failure can lose that unsynced
tail. See [final recovery](research/final-rejoin-recovery.md) for the distinction.

This is SDK-level capture, not a packet recorder. The SDK can filter repeated
sequences and retry transport calls. Interrupted responses, process or disk
failures can leave gaps. **An intent without a result means an unknown server
outcome.** Do not blindly replay it. Practice dispatch and comparison do not
resume interrupted worlds or guarantee exactly-once actions. HTTP headers, keys
and raw exceptions are not journaled, and credential-shaped fields and text are
redacted. Other private data remains.

## Comparing two models during the event

A model is a dispatch strategy plus its settings. The server-backed default
compares fixed prices with the official starter at levels 1–8 on ten shared
seeds, creating **160 practice weeks** sequentially.

```bash
python compare.py run
```

Use explicit models and a smaller selection for a focused comparison.

```bash
python compare.py run --model-a models/delta.json --model-b models/epsilon-prime.json \
  --levels 8 --seeds screen-1 screen-2 --workers 8 --fast \
  --output runs/delta-vs-prime
```

Each pair shares a seed and level. A fresh output directory receives
`leaderboard.md`, `results.json` and one JSONL trace per world. Markdown goes to
stdout and progress to stderr. Results include scores, ledger and incident
metrics, exact settings, seeds, source revision, dirty-tree status, world IDs and
trace paths. This is practice evidence, separate from public rankings.

The leaderboard ranks qualifying-week count first, then mean margin across all
sampled weeks. It uses each official `ranked` flag. Neither model is recommended
if neither qualifies. Differences are consistently **B − A**. Weekly percentages
are averaged per week rather than pooled across orders, and overall results
weight the requested levels equally.

### Speed and interruption

`--workers` defaults to 1 and accepts 1–8. Each worker owns a process, connection
and world. The runner caps concurrency at observed free team slots, though other
processes can race for them. Team-wide API limits still apply.

`--fast` skips stops at declared bookkeeping events, daily score reads and end
roster/reveal downloads. It retains every event at its original handler time,
actions, journaling, final score and endpoint snapshot. A passive handler that
queues actions stops the run. Built-in starter, fixed, Alpha and Beta classes
opt in. A custom subclass must declare its own `passive_wake_events`. Use normal
mode for full diagnostics or fetch a completed world's reveal later.

The wrapper requests gzip, reuses connections and caches the public map. Alpha
reuses initial snapshot/map/roster captures. `results.json` records per-week
`seconds` and transport `timing`. `--no-compression` permits a transport comparison.
The SDK still validates requests, waits for rate limits and retries. The following
public-map benchmark needs no key or world, but does need the service and kit.

```bash
python performance.py --samples 8
```

It alternates compressed and uncompressed reads over a warm connection, measuring
the host's network path rather than a whole week's runtime. More hosts do not
increase the team's limits.

Outputs are checkpointed after each week. A failed worker stops new launches
while other active weeks finish. Ctrl-C asks workers to stop between API calls.
Failed worlds are preserved unless `--delete-on-error` was requested. Incomplete
or mismatched pairs cannot produce a leaderboard.

Repeat the same command and output path with `--resume` to reuse completed weeks.
Revision and Python source hashes, settings, server, fast mode, levels and seeds
must match. Worker count may change. Failed attempts get fresh trace paths and
old evidence stays in the checkpoint. Resume neither deletes nor resumes an
unfinished world. A POSIX file lock permits one controller per output directory.
Use a new directory when changing code or selections.

### Read comparison results offline

These commands need the installed kit because `compare.py` imports it, but need
no key or simulator connection.

```bash
python compare.py report runs/delta-vs-prime/results.json
python compare.py report runs/delta-vs-prime/results.json --output runs/comparison.md
```

The second command requires a fresh Markdown output file.

### Model definitions

Copy [models/fixed.json](../models/fixed.json) to compare different fixed amounts.
Give the copy its own name and settings.

```json
{
  "name": "Fixed €350 / €180",
  "factory": "fixed",
  "settings": {"dealer_price": "350", "driver_fee": "180"}
}
```

Custom factories use `your_module:your_factory`, receive
`(world, level, now, journal, **settings)` and return a `dispatch.JournalDesk`
subclass. Preserve inherited `handle` and `read_results` logging. `JournalDesk`
is the starter with logging and no pricing changes. Factories import trusted
local Python code, so review them before loading. Model JSON contains no keys.

### Model package compatibility

Implementation code and JSON configs live in `models/`. New factories use names
such as `models.delta:make_delta`. The comparison and sweep loaders also accept
legacy names such as `delta:make_delta`, preserving saved plans and queues.

Importing `models` registers eleven legacy import aliases. After that,
`import gamma` and `import models.gamma` resolve to the same module, classes
and monkeypatches, and old pickled module names resolve. There are no root shim
files, so standalone scripts using legacy imports must import `models` first.

For relocated modules, `load_model` and `model_from_spec` retain legacy factory
spelling in the returned `Model.spec`. Source JSON can use package spelling
without breaking checkpoint comparisons, quote receipts or rehearsal hashes.
The `fixed`, `starter` and external-package factories are unchanged.

### Parameter sweeps

The sweep runner tests several settings on shared practice seeds. Save this
minimal example as a local `runs/plan.json`.

```json
{
  "factory": "models.gamma:make_gamma",
  "level": 8,
  "seeds": ["gamma-t01"],
  "base": {"win_target_bps": 3000, "opening_fee_bps": 8000, "max_km": 500},
  "variants": {"baseline": {}, "long700": {"long_max_km": 700}}
}
```

```bash
python scripts/sweep.py runs/gamma-screen runs/plan.json
```

This is server-backed and fast by default. Unlike fast comparisons, sweeps also
save end reveals. Outputs include compressed traces/reveals, `runs.jsonl` and
`summary.md`. Repeating a plan skips completed variant/seed pairs. Keep the plan,
code and output directory tied to the same experiment, as a sweep rerun does not
perform the comparison runner's full identity checks. `SWEEP_WORKERS` defaults
to 8. `SWEEP_PAUSE_FILE` can name a local file that blocks new worlds while
active weeks finish. Removing it allows queued work to resume.

### Public ranking runs

```bash
python scripts/board.py models/epsilon-prime.json --runs 5 --fast
```

The default level is 8 and the default run count is 1. `--runs 5` completes a
round's five worlds sequentially. Rankings were public and could not be retried
or taken back. Only one unfinished ranking run per level was allowed. Stopping
or deleting one still counted and left the server to finish without the team.


### Final mode and recovery

These commands contacted the event service, including the rehearsal.

```bash
python final.py models/epsilon-prime.json --quiet
python final.py models/epsilon-prime.json --rehearse rehearsal-1 --quiet
```

The first waits for or attaches to a live final/test final and consumes WebSocket
events. The second creates or resumes a paced level-8 practice world, approximating
the live clock. `--minutes-per-second` defaults to 5. API stalls slow rehearsal
ticks, so it cannot reproduce every timing hazard of an independent final clock.

After a crash, repeat the same command with the same model and output directory.
The default `runs/final/` holds compressed traces, world/model-specific checkpoints,
quote receipts and rehearsal manifests. Gamma/Delta-based strategies rebuild
snapshot/history state and use matching local evidence to restore learner and
pair state. Missing or invalid checkpoints fall back to replay, which can be
approximate without receipts and original local state. Unknown in-flight writes
still require reconciliation. This is not an exactly-once guarantee.

Ctrl-C stops the process, not a live final's clock. The runner loads its model
once and exits after one event. It neither reloads edited JSON nor automatically
waits for the next event. Historical continuous standby required one supervised
process, restarting even after a successful exit. Changing models during a world
is not a state-preserving restart. See [recovery details](research/final-rejoin-recovery.md)
and the [unannounced-event post-mortem](research/surprise-final-postmortem.md),
including the documented limits of receipt-free replay.

## Event workflows on GitHub

The [Checks workflow](../.github/workflows/checks.yml) installs the kit, runs the tests and exercises the demo
and command interfaces on pull requests and pushes to `main`. Tests need no key,
but installing the kit needs its download host.

The server-backed **Practice comparison** workflow reads repository secrets
`SPREAD_KEY` and optional `SPREAD_URL`. Manual dispatch selects a level or `all`
and one shared seed. Defaults compare fixed prices with the official starter at
all eight levels, creating 16 practice weeks. One level creates two weeks.

The `run-practice` label on a same-repository pull request instead requests two
level-4 weeks on `github-pr-smoke-1`. Remove and reapply the label to request
another run. Fork pull requests are excluded. Adding secrets or pushing code
does not itself launch practice. Practice workflows serialize with each other,
use up to eight workers and retain full captures. Local jobs still share team
slots and rate limits.

The run summary contains Markdown results. Artifacts named
`practice-comparison-<run-id>-<attempt>` contain available reports, results and
traces, including partial failure output, with 14-day retention. Download before
expiry. Cancellation or timeout can leave an unfinished world. Preserve trace
world IDs for inspection rather than assuming cancellation cleaned up the server.

## Event schedule and run limits

This is a historical record for **13–15 November 2026**, in **Helsinki time
(EET, UTC+2)**. It is not a current service schedule. The final moved from the
published 08:00 Sunday start to **09:00 Sunday, 07:00 UTC**, ending at about
09:34. [Saved final evidence](research/final-board.md) records the change.

| Event | Recorded schedule or rule |
| --- | --- |
| Ranking rounds | Published openings were Fri 19:30, Sat 00:00, 09:00, 12:00, 15:00, 18:00, 21:00, and Sun 00:00, 03:00, 06:00. A round stayed open until its successor. |
| Ranking allowance | Five secret weeks per level per round, played sequentially. Exhaustion returned HTTP 409. A run belonged to the round in which it was created, even if it ended later. Deleting it still counted. |
| Practice | Unlimited total weeks, with a published limit of eight unfinished worlds including forks and rankings. Late in the event we observed twelve active slots. Completed/deleted practice worlds freed slots. |
| Test finals | Sat 14:00 and 20:00, registered 15 minutes before start, about 19 minutes long and beginning Thursday in the simulated week. One world per team per event, with restart attaching to that world. |
| Real final | Sun 09:00 after rescheduling, one secret level-8 week per team, about 34 minutes. The top ten qualifying teams advanced to jury judging. |
| Junction submission | Preliminary Fri 23:59, final Sun 10:00. One team submission with a team-page hash, code link and presentation, ideally 5–10 slides or a short video. |

Ranking-round totals combine five weeks, while the final used one. Different
events used different seeds. The [results index](research/README.md) records
which positions were final.
