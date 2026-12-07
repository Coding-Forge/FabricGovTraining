# Lab 2: Classify every received attempt

**Timebox:** 15 minutes of practice inside the 30-minute quality module.
**Mode:** Local execution by default. **Reference:**
[Ingestion/quality lesson](../03_ingestion_and_quality.md).

## 1. Run the checker

Use Lab 1's unchanged default raw file and a new output directory:

```bash
python lessons/session_05/rti_reference/code/event_quality.py \
  --input lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --output-dir lessons/session_05/rti_reference/rehearsal/pair01/quality \
  --late-after-seconds 120
```

Open the three quality files. Write the conservation equation and the sum of
primary reasons. Compare the whole-file [answer key](../artifacts/expected_results.md),
not a sampled subset.

## 2. Trace individual evidence

Find the accepted row from source line 1, duplicate reject from line 2,
malformed-measurement reject from line 4, and accepted late row from line 5.
For each, explain ID, raw/normalized value, primary reason or flags.

Explain why duplicates are already inside twelve rejects, why the three late
rows also contribute to the six out-of-order flags, and why fourteen
out-of-range readings are not fourteen rejects.

## 3. Check the changed input

Run the same checker against `late_only.jsonl` into a fresh `late_quality`
directory. Expected: 20 accepted, zero rejected, one late and two out of order.
Explain why changing fault switches changed quality counts, not the validity
of the lateness rule.

## Optional validated tenant branch

Use only the facilitator's preflighted ingestion/query instructions; this
package does not supply them. Record produced and actual received attempts
separately. Verify transport failures/retries, mapping, approved service receipt
clock, rule parity and retained IDs/reasons. Do not substitute the simulated
arrival for service latency or silently equate produced with received.

If the branch is blocked, return to local classification and record the
finding. Do not paste commercial-cloud KQL or bypass connection controls.

## Submit and check

Save raw/accepted/rejected/summary evidence, conservation equation, four traced
records and execution state. If the default count differs, investigate raw
scope, parameters and output folder rather than changing expected counts.

**Pass:** `60 = 48 + 12`, four reasons at three each, 3 late and 6 out of order,
all source lines accounted for. **Tenant pass is separate:** actual receipt,
mapping and intended identity must additionally be verified.
