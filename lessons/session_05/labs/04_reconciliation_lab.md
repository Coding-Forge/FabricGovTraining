# Lab 4: Close a window and explain mismatches

**Timebox:** 12 minutes of practice inside the 20-minute handoff module.
**Default mode:** Design only; no transfer or reconciliation notebook supplied.
**Reference:** [Durable reconciliation](../05_durable_reconciliation.md).

## 1. Write the comparison contract

Use the default seed-5, sixty-record raw scope. Set event interval to
`[2026-11-30T23:57:00Z, 2026-12-01T00:01:00Z)` and simulated arrival cutoff to
`2026-12-01T00:02:00Z`. Write normalized key, decimal comparison, schema
version, quality policy, duplicate scope and expected accepted count: 48.

State what changes if event start is midnight: the three late source readings
and first out-of-order-only reading are excluded, leaving 44. The local checker
does not apply a window filter; this is an explicit comparison design.

## 2. Classify these handoff scenarios

| Hypothetical durable output | Expected discrepancy |
| --- | --- |
| All 48 accepted rows, identical values | 48 matched-identical; no unmatched |
| Last DEVICE-01 event omitted | 47 matches; operational-only ID ending `000019` |
| Same 48 IDs, one temperature changed | 47 identical; 1 matched-different |
| One ID omitted and one unrelated ID added | Equal totals; 1 operational-only and 1 durable-only |
| All 60 raw attempts copied as accepted history | 12 extra attempts; duplicate/invalid policy mismatch |

Identify which scenarios a row-count-only check would miss.
Define the evidence columns for key, source/run, window, side and changed field.
Do not modify the raw input to manufacture agreement.

## 3. Decide how to revise late history

An event arrives after closure. Assign an owner and choose a reviewed versioned
revision or separate late-evidence queue. State how operational and durable
comparisons will be rerun under the same revision and how retries avoid
uncontrolled duplicates. The worksheet decision is not an implemented policy.

## Optional validated tenant branch

Only use a separately rehearsed route and comparison under assigned identities.
Capture operational and durable exports for the identical window/cutoff.
Compare keys both directions, duplicate IDs, field values, and per-device
counts/sums. Save unmatched/different evidence and actual target lineage.
Do not run Session 04 Warehouse scripts on this different contract.

**Pass for design:** Complete window and mismatch worksheet plus owned revision
policy. **Pass for execution:** Two real scoped datasets and their actual
comparison evidence; a hypothetical worksheet cannot satisfy this state.
