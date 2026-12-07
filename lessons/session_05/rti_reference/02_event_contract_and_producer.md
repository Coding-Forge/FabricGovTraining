# Lesson 2: Event contract and synthetic producer

**Outcome:** Predict identity, typing, lateness and replay behavior before
running code. **Exercise:** [Lab 1](labs/01_event_contract_lab.md).

One event represents one device reading, not a daily average or ingestion
attempt. One physical input line represents one received attempt. Duplicate
attempts must remain explainable even when only one event enters accepted data.

## Version 1 contract

| Field | Accepted rule | Meaning |
| --- | --- | --- |
| `event_id` | Nonblank string, trim and uppercase | Synthetic globally unique ID within this file's namespace |
| `device_id` | Nonblank string, trim and uppercase | Device key |
| `site_id` | Nonblank string, trim and uppercase | Site grouping |
| `source_system` | Nonblank string, trim and uppercase | Lineage |
| `event_time_utc` | Valid `YYYY-MM-DDTHH:MM:SSZ` | Source reading time |
| `ingest_time_utc` | Same format; not before event time | Simulated arrival for this rehearsal |
| `temperature_c` | Finite number or numeric string, -50 through 100 inclusive | Measurement; normalized to decimal string |
| `status_code` | Exactly `OK`, `WARN`, or `ERROR` | Source report; not derived from temperature |
| `schema_version` | Integer 1; boolean is not an integer version | Supported payload contract |

Keys are case-insensitive in this teaching contract. Do not silently apply that
choice to a case-sensitive production source. Event ID alone is the rehearsal
identity; a multi-source production design must confirm a global namespace or
use a source-plus-ID key. Extra payload fields are retained but not validated.
All nine fields above are required.

## One primary rejection reason

The [checker](code/event_quality.py) applies this precedence:

1. JSON parsing, then object shape.
2. Supported schema version.
3. Required keys in order: event, device, site, source system.
4. Timestamp syntax/calendar validity, then event time after arrival.
5. Measurement validity/range.
6. Status enumeration.
7. Duplicate normalized event ID among previously accepted events.

The first **valid** occurrence claims identity; later valid occurrences are
rejected as `duplicate_event_id`. An invalid occurrence does not claim the ID.
A valid conflicting payload with the same ID is still rejected and preserved
for investigation, not treated as a correction. Production conflict handling
and cross-run state remain design decisions.

Keep the raw line and line number for each reject. A reason count represents
records, not all defects. Blank lines are records rejected as `invalid_json`.

## Lateness, order and operating thresholds

Latency is arrival minus source time. **Greater than 120 seconds** is late;
exactly 120 is not. Late readings remain accepted in this rehearsal.
Out of order means source time is below the greatest source time already
accepted for that normalized device in physical file order. Equal times are
not out of order. A row can be both late and out of order.

Temperatures below 15 or above 30 are outside the **teaching operating range**,
but remain valid measurements. A value of 35 is operationally interesting;
`sensor error` is invalid. Do not turn a quality rule into an alarm threshold
or assume these synthetic bounds are customer policy.

## Deterministic evidence

Read the [producer switches](code/README.md) and predict the first twenty
records. The default sixty contain three repeated fault cycles.
`--rate` paces file writes; it does not create real receipt timestamps.
Changing the seed changes measurement values; changing switches changes fault
injection. Record all parameters with the run.

**Completion check:** Explain why 60 physical lines can yield 48 unique
accepted readings, and why late/duplicate counts cannot all be added as
disjoint buckets.
