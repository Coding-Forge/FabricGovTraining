# Session 05 labs: Setup, evidence and recovery

**Use:** Participant starting point and facilitator preparation.
Complete [mandatory prerequisites](../prerequisites.md) before delivery.
Synthetic data only; no production targets, customer payloads or credentials.

## Execution modes

Labs 1 and 2 run locally with Python 3.9+ and no external dependencies.
Labs 3 and 4 are metric/reconciliation design exercises in this first build.
A live branch requires separately developed, tenant-validated instructions.
No KQL pack, service adapter, visual, or reconciliation notebook is included.

For each lab record **participant executed**, **presenter demonstrated**,
**prepared evidence reviewed**, **design only**, or **blocked**, plus the
actual environment. A file replay does not validate a service connector.

## Prepare one run per pair

Run from the repository root. Replace `pair01` with the assigned pair/run name:

```bash
python -m unittest discover -s lessons/session_05/code -p 'test_*.py' -v
mkdir -p lessons/session_05/rti_reference/rehearsal/pair01
python lessons/session_05/rti_reference/code/telemetry_producer.py \
  --output lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --count 60 --seed 5
python lessons/session_05/rti_reference/code/event_quality.py \
  --input lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --output-dir lessons/session_05/rti_reference/rehearsal/pair01/quality
```

The facilitator rehearses these commands before class; learners perform them
when directed in Labs 1 and 2. If files are already staged, say so and use a new
run folder for independent execution. Do not claim inspection as creation.

Expected result: [60 raw, 48 accepted, 12 rejected](../artifacts/expected_results.md).
Keep raw input separate from quality outputs. The three output files are
`accepted.jsonl`, `rejected.jsonl`, and `summary.json`; none is a live-store
export or durable Lakehouse table.

## Evidence and order

| Step | Evidence to save in approved location |
| --- | --- |
| Architecture | Completed [decision record](../artifacts/architecture_decision.md) |
| [Lab 1](01_event_contract_lab.md) | Parameter record, raw JSONL, fault predictions |
| [Lab 2](02_ingestion_quality_lab.md) | Quality outputs, conservation equation, traced records |
| [Lab 3](03_operations_lab.md) | Metric contract and visual sketch, or actual validated tenant evidence |
| [Lab 4](04_reconciliation_lab.md) | Window contract, mismatch worksheet and revision policy |
| Operations/exit | [Runbook](../artifacts/runbook.md), [findings](../artifacts/gcc_high_findings.md), completion ledger |

Copy the blank record templates to the approved working/evidence location.
Do not put completed customer-specific records in the public repository.

## Safe rerun and reset

The producer refuses existing output files; the checker refuses an existing
quality directory. This is intentional evidence protection. Use a new
`pair01_run02` directory and record whether it is an unchanged replay or changed
parameters. There is no automatic deletion, append, reset or tenant write.

If a command fails, keep the error and any partial evidence; do not use an
incomplete summary as a pass. Diagnose Python version, paths, read/write access
and parameters. Retry into a fresh directory only with the intended scope.
Do not loosen access controls or overwrite another learner's output.

At the agreed retention date, the owner removes only identified rehearsal
outputs or training items after review. Never delete a shared workspace or
recursively clear a broad folder as a lab reset.
