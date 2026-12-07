# Lab 1: Predict and produce synthetic telemetry

**Timebox:** 15 minutes of practice inside the 35-minute contract module.
**Mode:** Local participant execution, or labeled presenter demonstration.
**Reference:** [Contract lesson](../02_event_contract_and_producer.md).

## 1. Predict before running

For the default sixty records, write predictions for raw, duplicate,
missing-device, malformed-measurement, unsupported-version and late counts.
Explain why a temperature of 35 can be valid but operationally interesting.
Decide whether exactly 120 seconds is late.

Record count 60, seed 5, all six faults, rate 0, schema version 1 and the
producer's fixed timestamp anchor. Predict which one-based source lines carry
faults in the first twenty records.

## 2. Produce the raw file

From the repository root, use your assigned fresh pair folder:

```bash
mkdir -p lessons/session_05/rti_reference/rehearsal/pair01
python lessons/session_05/rti_reference/code/telemetry_producer.py \
  --output lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --count 60 --seed 5 --rate 0
```

Open JSONL in an approved text editor. Count all sixty physical lines. Compare
lines 1 and 2, then inspect lines 3-7. Do not edit, clean or resave the raw file.
Confirm that the duplicate is an exact payload replay, including timestamp.

## 3. Test one changed requirement

Predict a twenty-record stream with only late/out-of-order faults, then run:

```bash
python lessons/session_05/rti_reference/code/telemetry_producer.py \
  --output lessons/session_05/rti_reference/rehearsal/pair01/late_only.jsonl \
  --count 20 --seed 5 --faults late out_of_order
```

Keep the default input for Lab 2. The changed input should have no duplicate,
missing-device, malformed-measurement or schema fault. Late/order flags should
not imply rejected data.

If time remains, compare paced versus unpaced output in separate files.
Pacing changes emission speed, not event or simulated arrival timestamps.
It does not prove a service can keep up with that rate.

## Submit and check

Save raw input, parameter/prediction record, and execution state. Explain
event grain, physical-attempt grain and identity scope. Use the
[answer key](../artifacts/expected_results.md) after predictions.

**Pass:** Sixty default lines exist, intended faults are identified, original
raw data is preserved, and simulated arrival is not described as service receipt.
**Blocked:** Record the failing command and owner; inspect presenter-generated
evidence without claiming participant execution.
