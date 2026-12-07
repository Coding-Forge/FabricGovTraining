# Session 05 operating and delivery runbook

**Blank template:** Copy to the approved customer evidence location.
Do not put completed customer details in the public training repository.

## Readiness and ownership

| Field | Record |
| --- | --- |
| Package snapshot, run ID, date and approved scope | |
| Presenter, lab lead, timekeeper and backup | |
| Participant/pair assignments and isolated targets | |
| Scope decision and calendar-conflict resolution | |
| 3-5-business-day check and preceding-day reconfirmation | |
| Selected per-module mode and reviewer approval | |
| Actual resource/path/identity details (no secrets) | |
| Evidence location, retention date and cleanup owner | |

## Run contract and checkpoints

| Stage | Required record | Actual result / owner |
| --- | --- | --- |
| Producer | Count, seed, fault switches, rate, raw path | |
| Receipt | Actual service attempts/clock, or local file only | |
| Quality | Raw, accepted, rejected, reasons, duplicate/late/order counts | |
| Operational | Source/window, metric, freshness, action owner | |
| Durable | Target/export, closed interval, cutoff, revision | |
| Comparison | Both-direction keys, duplicates, values, aggregates | |

Record local `ingest_time_utc` as simulated. The baseline expectation is
60/48/12 only for default parameters; it does not certify service receipt.

## Failure or delayed-path entry (copy per incident)

| Field | Record |
| --- | --- |
| Symptom, UTC detection time and affected stage | |
| Last successful checkpoint and bounded scope | |
| Error/approved diagnostic and evidence state | |
| Stop condition and response timebox | |
| Owner and escalation contact | |
| Retry authorization, exact raw scope and identity policy | |
| Fresh local output folder or approved tenant retry target | |
| Fallback and its validation limits | |
| Closure/revision decision and remaining discrepancies | |
| Next test, due date and customer reviewer | |

## Safe execution and recovery

For the local path, follow [lab setup](../labs/README.md): immutable raw input,
new output folder per attempt, no network calls, no automatic reset.
If output writing fails, preserve the partial run and label it incomplete.
For a tenant path, stop producers and alter schedules only with the item
owner's approval; confirm isolated targets before any write or cleanup.
Never bypass identity/network rules or delete shared resources to recover.

## Exit ledger

| Output | Execution state / environment | Evidence | Owner / follow-up date |
| --- | --- | --- | --- |
| Architecture | | | |
| Event contract / producer | | | |
| Whole-input quality | | | |
| Operational metric / visual | | | |
| Durable reconciliation | | | |
| Failure runbook / GCC High findings | | | |

States: participant executed, presenter demonstrated, prepared evidence
reviewed, design only, blocked. Complete every row; leave unresolved tenant
gates open rather than marking the whole session successful.
