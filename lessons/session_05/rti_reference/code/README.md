# Session 05 offline examples

These examples are bounded teaching tools, not a scalable stream processor or
production connector. Use Python 3.9+; all imports are standard library.
There is no `requirements.txt` because no external dependencies are needed.

## Producer

Run from the repository root; create the destination parent first:

```bash
mkdir -p lessons/session_05/rti_reference/rehearsal/pair01
python lessons/session_05/rti_reference/code/telemetry_producer.py \
  --output lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --count 60 --seed 5 --rate 0
```

`--count` allows 1-100,000 physical records. The default is deliberately small.
`--rate` is finite, nonnegative records/second; zero writes without pacing.
Pacing changes wall-clock write timing, **not** payload timestamps. All events
are anchored to December 1, 2026 UTC. `ingest_time_utc` is a simulated arrival,
not an actual service clock.

Default fault slots repeat every twenty records:

| Zero-based slot | Fault | Default treatment |
| --- | --- | --- |
| 1 | Exact replay of slot 0 | Duplicate rejection |
| 2 | Empty device key | Missing-device rejection |
| 3 | `sensor error` measurement | Measurement rejection |
| 4 | Source time moved back 180 seconds | Accepted, late and out of order |
| 5 | Source time moved back 10 seconds | Accepted, out of order |
| 6 | Schema version 2 | Unsupported-schema rejection |

Use `--faults` with no values for clean data, or list only the named faults:

```bash
python lessons/session_05/rti_reference/code/telemetry_producer.py \
  --output lessons/session_05/rti_reference/rehearsal/pair01/late_only.jsonl \
  --count 20 --faults late out_of_order
```

Supported names: `duplicate`, `missing_device`, `measurement`, `late`,
`out_of_order`, `schema`. A partial cycle includes only slots it reaches.
The same count, seed, and switches give the same JSONL bytes. Seed changes
measurement values and the synthetic ID namespace, not fault placement.
Do not combine differently configured runs as independent production streams:
IDs repeat within the same seed. Replay uses those repeats intentionally.

Generation (`generate_events`) and file writing (`write_jsonl`) are separate.
A future approved adapter can consume the generator; none contacts a service
today. Output uses exclusive file creation, so retries cannot silently replace
the original evidence.

## Quality checker

```bash
python lessons/session_05/rti_reference/code/event_quality.py \
  --input lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --output-dir lessons/session_05/rti_reference/rehearsal/pair01/quality \
  --late-after-seconds 120
```

The output directory must not already exist. The checker reads the entire file
in physical line order and writes:

| File | Meaning |
| --- | --- |
| `accepted.jsonl` | Typed/normalized valid, unique events with source line and operational flags |
| `rejected.jsonl` | One primary reason per rejected record, with source line and original raw line |
| `summary.json` | Raw/accepted/rejected counts, reasons, flags, and clock/scope caveats |

Blank lines count as invalid JSON records. UTF-8 decoding or file-access errors
stop the run; do not claim a complete classification if the command fails.
Do not treat partial files from a failed write as a completed run. Preserve
them for diagnosis and retry into a new folder.

All records must be classified before counting; a sample is not a batch check.
Rules and precedence are in the [contract lesson](../02_event_contract_and_producer.md).
The duplicate set and per-device ordering state are **input-file scoped** and
held in memory. The tool does not deduplicate across files, checkpoint restarts,
close streaming windows, or persist a durable history.

## Validation

```bash
python -m unittest discover -s lessons/session_05/code -p 'test_*.py' -v
```

Tests cover deterministic/paced output, individual faults, whole-file
reconciliation, malformed input, primary-reason precedence, timestamp and
measurement boundaries, normalized identity, lateness, and CLI overwrite
protection. They do not verify Spark, SQL, KQL, ingestion, tenant access, or
capacity behavior. See the [baseline answer key](../artifacts/expected_results.md).
