# Lesson 5: Reconcile a closed event window

**Outcome:** Design a comparison that detects missing and different events,
not just equal row counts. **Exercise:** [Lab 4](labs/04_reconciliation_lab.md).
**Status:** Design worksheet only; no durable transfer or notebook is supplied.

The earlier migration scenario compared differently structured extracts.
Here the operational store and durable history are two representations of the
same event set. Normalize their contracts, define complete comparable input,
and preserve mismatches instead of making totals agree by dropping records.

## Close the comparison scope

Use a half-open event-time interval **[start, end)**, a source/run scope and a
separate arrival cutoff. Record timezone, timestamp precision, schema version,
key normalization, quality rules and duplicate policy on both sides.

For the default local exercise use:

```text
event window: [2026-11-30T23:57:00Z, 2026-12-01T00:01:00Z)
arrival cutoff: 2026-12-01T00:02:00Z (simulated clock)
source: S05-SYNTHETIC; producer seed: 5; raw records: 60
```

This window deliberately includes the injected late and out-of-order source
timestamps. A midnight start excludes four accepted rows: the three late
readings and the first out-of-order-only reading. Its expected count is 44,
not 48.

The checker classifies a finite file; it does **not** implement these window
filters or close a live stream. In a continuous path, verify receipt is complete
for the cutoff and apply an approved lateness/watermark policy. A fixed
two-minute cutoff here is teaching metadata, not proof of completeness.

## Compare business rows

1. Preserve raw and reject scope. Materialize valid unique events with lineage.
2. Obtain the same closed operational and durable scope, through a validated
   export/copy/connector. No route is assumed supported.
3. Normalize keys, exact decimal temperatures and UTC timestamps consistently.
4. Compare event IDs in both directions: operational-only, durable-only,
   matched-identical, matched-different. Detect duplicate IDs on either side
   before joining.
5. Compare count, temperature sum and out-of-range count by device/window.
   Calculate averages from sums/counts, not averages of averages.
6. Preserve unmatched and field-level differences with a run/window ID; record
   the action owner rather than silently correcting history.

Equal counts can hide one missing ID and one extra ID. Equal averages can hide
offsetting value changes. Row identity and value comparisons are mandatory.

Late events after closure require an agreed revision or separate late-evidence
path. Neither silent overwrite nor permanent discard is the default decision.
Document approval and history versioning before implementing either.

Reuse Session 04's explicit normalization, bidirectional row comparison and
isolated-target safety patterns. Its Warehouse scripts and notebook outputs
are not an RTI handoff implementation.

**Completion check:** A window contract, expected counts, mismatch taxonomy
and retry/revision policy. Claim tenant reconciliation only after two actual
exports/targets and their comparison were run successfully.
