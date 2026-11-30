# Lesson 3: Ingest, inspect and classify the complete input

**Outcome:** Prove count conservation without concealing invalid or replayed
events. **Exercise:** [Lab 2](labs/02_ingestion_quality_lab.md).

## What the offline path proves

The producer writes finite raw JSONL; the checker visits every physical line.
It normalizes accepted fields, preserves rejected raw lines, and reports:

```text
raw_records = accepted_records + rejected_records
rejected_records = sum(primary rejection reason counts)
duplicate_records is included in rejected_records
late and out-of-order flags are subsets of accepted_records
```

The [default answer key](artifacts/expected_results.md) is **60 = 48 + 12**.
Count conservation alone is necessary but insufficient: confirm which IDs
were retained, why each reject was classified, and that no source line vanished.
First inspect a small example, then run the whole file. A successful JSON parser
does not prove device keys, measurements, schema or identity are valid.

Reuse Session 04's raw-preservation, explicit-type, quarantine and whole-batch
checks. Do not reuse its telemetry schema or expected counts.

## What a tenant ingestion test must additionally prove

Agree the source scope and finite send count. Separately record produced,
actually received, accepted and rejected attempts. An ingestion transport may
retry or discard malformed envelopes before query code sees them; account for
those outcomes explicitly. Do not assume service received = produced.

Capture approved service receipt time in a separate field, preserving
`ingest_time_utc` as simulated payload data. Confirm mapping and timestamp
precision. Service-latency metrics must use the real receipt clock, not the
producer's simulated two-second delay.

Preflight connector identity, raw landing, parser behavior, retry behavior,
query access and reject retention. Reproduce the same quality rules and check
IDs and reasons, not merely totals. KQL packs must be built only after the
required GCC High query experience passes validation; none are supplied here.

## Failure checkpoint

Stop a bounded attempt if receipt does not stabilize within the preflighted
timebox. Record source scope, send count, receipt count, last successful stage,
approved diagnostics, owner and retry decision. Preserve the raw input.
Switch to local quality classification if the live route is not ready.
This preserves learning but does not validate the service or connector.

**Completion check:** A complete quality ledger and one traced accepted,
rejected and duplicate record, with the actual execution mode stated.
