# Checking a second reader for dealer notes

A line about a delivery deadline can look like a pickup restriction.
We built an offline benchmark to compare [our parser](../../models/notes.py)
with facts extracted by a language model. Cheap-Drive used the local parser
during competition. The benchmark accepts previously saved responses and
makes no calls to a model provider.

The [validator](../../models/gemini_notes.py) checks exact text spans,
dates and field types. A valid span can still mean the wrong thing. One
[test](../../tests/test_gemini_notes.py) uses a real delivery clause as a
pickup rule. It passes the structural check and fails the meaning check.

## Local use

```bash
# This command needs only Python's standard library and models/notes.py.
python3 scripts/benchmark_gemini_notes.py contract

# The benchmark also uses the repository's existing pinned spread dependency.
.venv/bin/python scripts/benchmark_gemini_notes.py benchmark \
  runs/gemini/private-development.jsonl \
  --responses runs/gemini/private-responses.jsonl \
  --model gemini-3.5-flash-lite --enable-assisted
```

Without `--enable-assisted` the benchmark keeps Delta’s deterministic
interpretation. The optional merge can tighten a restriction but cannot
remove an existing one. That also means it can preserve a false positive.
The experiment established no accuracy or latency advantage in the final.

## Private input files

Keep labeled notes, response caches and timing data under ignored `runs/`.
The command prints aggregate measurements. The data described below is
private and isn’t part of this repository.

Each fixture line has exactly `id`, `note` (original string), `arrived_at`
(world-minute integer), `language` (`fi/sv/en/mixed`), `split`
(`development/holdout`), `gold` and `adjudication`. `gold` is a complete instance
of the emitted response schema, with status `extracted` and independently
adjudicated exact evidence. `adjudication` is
`{"status":"independent","reviewers":["reviewer-a","reviewer-b"],"reveal_used":false}`.
The CLI checks these declarations, not actual independence. Keep holdout files
separate; the default selected split is development.

Each cache line is `{"key":"<cache_key(text, arrival, model)>","response":{...}}`,
where `response` is a saved **REST GenerateContent** response containing one
`candidates` item, `finishReason:"STOP"`, text-only `content.parts`, and optional
`usageMetadata`/`modelVersion`. Other envelopes require an explicit normalizer;
an Interactions response cannot silently stand in for GenerateContent. Duplicate
keys are rejected. One cache row represents one attempt, not a complete billing
ledger. Prompts, schema and configured model are included in the SHA-256 key
alongside original text and arrival; cache hits are local, not Google context
caching. Preserve returned modelVersion privately; the public aggregate only
counts its presence. Unknown/version-drifted caches need invalidation, not
indefinite reuse based on an alias.


[Original benchmark design and references](https://github.com/KotvicCodes/Cheap-Drive/blob/ba2ff5ebc97d5c2e5fde94e8295809cd7d1d0e6d/docs/research/gemini-notes.md)
