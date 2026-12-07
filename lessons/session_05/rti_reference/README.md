# Session 05: Real-time decisions and reconcilable telemetry

**Reference only:** This is the preserved former RTI package, not the current
Session 05 delivery. Start at the [current Session 05 guide](../README.md) for
Shortcuts, Mirroring, Direct Lake and Q&A. Dates, scope assumptions and build
plans below are historical and do not override the current delivery.

**Status:** Offline foundation built; RTI delivery scope and GCC High tenant
execution remain unconfirmed. Tentative delivery: December 7, 2026,
1:00-4:00 PM ET. The [original delivery plan](00_delivery_plan.md) remains the
planning source of truth, not evidence that its scope or date was approved.

This package applies the first implementation scope recovered from the prior
Session 05 discussions: deterministic telemetry, explicit quality rules,
focused tests, and learner/presenter documents. It extends Session 04 rather
than repeating notebook fundamentals. Shortcuts, Mirroring, and Direct Lake
remain a separate clinic unless the customer approves a changed agenda.

**Customer-requested missing topics:** Follow the
[customer topic build plan](customer_topic_build_plan.md) for Shortcuts,
Mirroring, Direct Lake, dedicated Q&A and the optional workshops. It proposes
a distinct delivery track; it is not completed lab content or an approved
replacement for this RTI agenda.

**Runnable now:** Python JSONL production and whole-file quality classification.
**Not supplied or validated:** Live output adapters, KQL query packs, RTI
visuals, or a stream-to-Lakehouse reconciliation notebook. Later lessons/labs
provide gated procedures and design exercises, not executable tenant solutions.
Local replay is not live streaming or Government-cloud capability evidence.

## Start here

| Role | Resource |
| --- | --- |
| Presenter | [Delivery guide](delivery_guide.md), then [mandatory prerequisites](prerequisites.md) |
| Participant | [Lab setup](labs/README.md), then [event contract lab](labs/01_event_contract_lab.md) |
| Technical lead | [Ingestion/quality lab](labs/02_ingestion_quality_lab.md) and [tenant findings record](artifacts/gcc_high_findings.md) |
| Maintainer | [Code guide](code/README.md), [expected results](artifacts/expected_results.md), and tests below |

| Lesson | Exercise / evidence |
| --- | --- |
| [1. Real-time decision framework](01_realtime_decision_framework.md) | [Architecture decision](artifacts/architecture_decision.md) |
| [2. Event contract and producer](02_event_contract_and_producer.md) | [Lab 1](labs/01_event_contract_lab.md) |
| [3. Ingestion and quality](03_ingestion_and_quality.md) | [Lab 2](labs/02_ingestion_quality_lab.md) |
| [4. Query and operational metrics](04_query_and_operations.md) | [Lab 3](labs/03_operations_lab.md) |
| [5. Durable reconciliation](05_durable_reconciliation.md) | [Lab 4](labs/04_reconciliation_lab.md) |
| [6. Operations and GCC High findings](06_operations_and_gcc_high_findings.md) | [Runbook](artifacts/runbook.md) and [findings](artifacts/gcc_high_findings.md) |
| [7. Exit review](07_exit_review.md) | Completed evidence ledger and owned follow-ups |

## Offline rehearsal

Python 3.9+ and its standard library are sufficient; no package installation,
Fabric account, endpoint, or credentials are required. From the repository root:

```bash
python -m unittest discover -s lessons/session_05/code -p 'test_*.py' -v
mkdir -p lessons/session_05/rti_reference/rehearsal/pair01
python lessons/session_05/rti_reference/code/telemetry_producer.py \
  --output lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl
python lessons/session_05/rti_reference/code/event_quality.py \
  --input lessons/session_05/rti_reference/rehearsal/pair01/raw.jsonl \
  --output-dir lessons/session_05/rti_reference/rehearsal/pair01/quality
```

Use a new pair/run folder for each attempt. Existing raw files and quality
directories are protected against overwrite. Keep generated learner evidence
out of source control; the local `.gitignore` excludes `rehearsal/`.

Default result: **60 raw = 48 accepted + 12 rejected**. The 12 include three
duplicates; do not add duplicates again. Three accepted rows are late, and six
are out of order; these flags overlap and are not extra rejection categories.
Compare with the [answer key](artifacts/expected_results.md).

No deck or PDFs are supplied in this first build. Share the complete Session 05
folder and the linked Session 04 references through an approved accessible
channel. The existing v1.0.0 release is a Session 03 package, not this session.
