# Leidos Fabric GCC High Session 05 delivery plan

**Planning status:** Draft for scope confirmation  
**Evidence reviewed:** Email, Teams planning notes, and prior lesson materials through November 30, 2026  
**Tentative delivery:** December 7, 2026, 1:00-4:00 PM ET  
**Environment:** Leidos GCC High tenant

## 1. Planning decision to confirm

The existing `session_04` package already covers the planned pro-code track:
notebooks, PySpark, data pipelines, Warehouse handoff, Git, and connected
VS Code authoring. A new one-day Real-Time Intelligence (RTI) request was
assigned for December 7, but the reviewed communications do not show whether
RTI replaced Session 04, was combined with it, or should be delivered
separately.

**Recommended working assumption:** Treat Session 05 as an RTI-focused
extension. Reuse Session 04 instead of rebuilding notebook and Spark
fundamentals. Keep Shortcuts, Mirroring, Direct Lake, and general Q&A as a
separate carry-over clinic unless Leidos explicitly asks to combine them.

Do not finalize labs or promise RTI features until each required experience is
verified in the Leidos GCC High tenant.

## 2. Confirmed customer needs

- Use the customer's own tenant for hands-on work rather than a
  demonstration-only session.
- Continue the developer track with practical, reusable examples.
- Retain the earlier migration-validation scenario: compare extracts from two
  systems with different structures and explain mismatches.
- Capture GCC High product gaps, limitations, and workarounds as formal
  findings for account-team follow-up.
- Address the requested carry-over topics:
  - Shortcuts and Mirroring
  - Direct Lake semantic models
  - Q&A
- Preflight workspace roles, capacity assignment, item creation, source paths,
  sample data, and supported orchestration before the session.

## 3. Delivery outcomes

By the end of the session, participants should be able to:

1. Explain the business and operational questions that justify a real-time
   design instead of a scheduled batch design.
2. Describe the validated GCC High architecture from event production through
   query, visualization, monitoring, and durable analytical storage.
3. Ingest a small synthetic telemetry stream using only tenant-validated
   services and connectors.
4. Query and validate event quality, including malformed records, duplicate
   identifiers, out-of-order timestamps, and late arrivals.
5. Build one operational visualization and trace each metric back to its event
   contract.
6. Reconcile streaming results with a durable Lakehouse or Warehouse result
   using a repeatable notebook or SQL check.
7. Record unsupported, missing, or behaviorally different GCC High features
   without substituting commercial-cloud behavior.

## 4. Scope boundary

### In scope

- RTI architecture and decision criteria
- Event contracts and test data
- Ingestion, query, visualization, and operational monitoring where validated
- Reconciliation with Lakehouse or Warehouse data
- Government-cloud preflight and findings capture
- Reuse of Session 04 notebook patterns where they support the RTI scenario

### Carry-over clinic or separate follow-up

- Shortcuts and Mirroring
- Direct Lake semantic model deep dive
- Tenant enablement, identity, licensing, and workspace access
- Copilot
- Broader security, network, compliance, and governance
- Adoption, support, and operating-model planning

### Out of scope unless explicitly approved

- Re-teaching the complete Session 04 notebook and Spark curriculum
- Commercial-cloud demonstrations presented as GCC High capability
- Production performance sizing or capacity commitments
- Production network or security changes
- Customer data ingestion before a data-handling agreement and source review

## 5. Scope decision gate

Confirm these items before building the final deck and labs:

| Decision | Current evidence | Required confirmation |
|---|---|---|
| December 7 purpose | Session 04 and RTI both appear in planning | RTI only, pro-code only, combined, or separate dates |
| Duration | Tentative three-hour hold | Confirm start/end and whether the 2:00-2:30 conflict is resolved |
| Audience | Pro-code developer persona is known | Confirm named attendees, skill level, and administrator support |
| Hands-on tenant | Leidos prefers its own tenant | Confirm workspace, capacity, roles, and item-creation rights |
| RTI feature set | No reviewed evidence proves the complete GCC High path | Validate every required item and connector in the tenant |
| Sample data | Reusable examples are requested | Confirm synthetic data is acceptable for the first RTI lab |
| Carry-over topics | Requested after the prior session | Confirm whether they belong in this session or a separate clinic |
| Delivery model | Unified funding was raised | Confirm delivery ownership and funding path |

## 6. Candidate three-hour run of show

This agenda assumes an RTI-focused Session 05 and must be adjusted after the
scope and tenant validation gates.

| Time | Module | Delivery mode | Completion evidence |
|---:|---|---|---|
| 0:00-0:15 | Goals, boundaries, and GCC High preflight | Discussion + live validation | Validated feature checklist and named fallback |
| 0:15-0:35 | When real time earns its place | Architecture decision exercise | Batch-versus-real-time decision record |
| 0:35-1:10 | Event contract and synthetic producer | Code walkthrough + lab | Valid event stream plus intentionally bad events |
| 1:10-1:40 | Ingest, inspect, and classify events | Guided lab | Accepted and rejected event counts reconcile |
| 1:40-1:50 | Break and environment checkpoint | Pause | Issues assigned or fallback activated |
| 1:50-2:20 | Query and operational visualization | Guided build | One traceable operational metric and visualization |
| 2:20-2:40 | Durable handoff and reconciliation | Notebook or SQL lab | Streaming result reconciles to durable analytical data |
| 2:40-2:55 | Operations, monitoring, and failure handling | Scenario review | Runbook entry for one failed or delayed path |
| 2:55-3:00 | GCC High findings and next actions | Exit review | Owners and dates assigned to open findings |

If Shortcuts, Mirroring, or Direct Lake must be included, either replace the
last 35 minutes with a focused clinic or schedule a separate session. Do not
compress the hands-on RTI lab to fit all four topics.

## 7. Proposed technical scenario

### Scenario

A device fleet emits readings that operations must inspect quickly while the
analytics team retains durable, reconcilable history.

### Event contract

Use synthetic data with this minimum schema:

| Field | Type | Purpose |
|---|---|---|
| `event_id` | string | Idempotency and duplicate detection |
| `device_id` | string | Business entity key |
| `site_id` | string | Operational grouping |
| `event_time_utc` | timestamp | Source event time |
| `ingest_time_utc` | timestamp | Arrival and latency analysis |
| `temperature_c` | decimal | Example measurement |
| `status_code` | string | Source-reported status |
| `schema_version` | integer | Contract evolution |
| `source_system` | string | Lineage |

The producer should intentionally generate a small number of:

- Duplicate `event_id` values
- Missing device identifiers
- Invalid measurement strings
- Late events
- Out-of-order timestamps
- Unsupported schema versions

### Completion questions

- How many events were produced, received, accepted, and rejected?
- Which rule rejected each invalid event?
- What is the event-to-ingest latency by site?
- Which devices are outside the agreed operating range?
- Does the durable summary match the operational result for a closed window?
- Which behavior is confirmed in GCC High, and which remains an open finding?

## 8. Coding example backlog

Build examples in this order so each one produces reusable evidence.

### Example 1: Synthetic telemetry producer

**Proposed path:** `code/telemetry_producer.py`

- Deterministic random seed
- Configurable event count and rate
- Explicit event schema
- Switches for duplicates, malformed values, and late events
- Output adapter isolated from data generation so the validated GCC High
  ingestion target can be selected without rewriting the scenario
- Local newline-delimited JSON fallback for rehearsal

### Example 2: Event quality query pack

**Proposed path:** `queries/event_quality.kql`

Create only if the required KQL experience is validated in GCC High.

- Parse and type the event contract
- Identify duplicate event IDs
- Classify invalid and unsupported records
- Calculate event-to-ingest latency
- Aggregate accepted events by device and time window
- Reconcile total, accepted, rejected, and duplicate counts

### Example 3: Operational query pack

**Proposed path:** `queries/operations.kql`

Create only if the required KQL experience is validated in GCC High.

- Latest status per device
- Rolling measurement summary
- Devices outside an agreed threshold
- Event volume and latency by site
- Late-arrival trend

### Example 4: Durable reconciliation notebook

**Proposed path:** `notebooks/01_reconcile_stream_and_lakehouse.ipynb`

- Read a closed event window from the validated RTI store or exported landing
- Read the corresponding durable Lakehouse table
- Normalize keys, timestamps, and measurements
- Compare counts and metrics by device and window
- Preserve unmatched and invalid records as evidence
- Reuse Session 04 patterns instead of duplicating notebook fundamentals

### Example 5: Architecture and findings records

**Proposed paths:**

- `artifacts/architecture_decision.md`
- `artifacts/gcc_high_findings.md`
- `artifacts/runbook.md`

Record the decision, validated services, identities, paths, failures, fallback,
owners, and follow-up dates.

## 9. GCC High validation matrix

Complete this matrix in the Leidos tenant. A successful commercial-cloud test
does not satisfy this gate.

| Capability to validate | Evidence required | Fallback if unavailable |
|---|---|---|
| Required RTI workspace item | Item can be created and reopened | Architecture walkthrough plus captured gap |
| Event ingestion path | Test events arrive with timestamps intact | File-based replay into a validated Fabric path |
| Required connector | Connection succeeds with approved identity | Synthetic producer using a supported endpoint or replay |
| Query experience | Saved query returns expected typed results | Notebook/SQL analysis over durable landing |
| Operational visualization | Visual refreshes from the validated source | Static result review plus design exercise |
| Durable handoff | Closed window lands in Lakehouse/Warehouse | Export/replay contract and reconciliation design |
| Pipeline/orchestration | Supported identity can execute and monitor | Direct scheduling documented as an interim pattern |
| Shortcuts | Target and identity work in GCC High | Dataflow Gen2 or approved copy pattern |
| Mirroring | Source and target combination is supported | Scheduled ingestion pattern |
| Direct Lake | Model mode and refresh behavior are verified | Validated alternative semantic model mode |

## 10. Proposed Session 05 file structure

```text
session_05/
|-- 00_delivery_plan.md
|-- prerequisites.md
|-- delivery_guide.md
|-- 01_realtime_decision_framework.md
|-- 02_event_contract_and_producer.md
|-- 03_ingestion_and_quality.md
|-- 04_query_and_operations.md
|-- 05_durable_reconciliation.md
|-- 06_operations_and_gcc_high_findings.md
|-- 07_exit_review.md
|-- code/
|   |-- telemetry_producer.py
|   `-- requirements.txt
|-- queries/
|   |-- event_quality.kql
|   `-- operations.kql
|-- notebooks/
|   |-- README.md
|   `-- 01_reconcile_stream_and_lakehouse.ipynb
|-- labs/
|   |-- README.md
|   |-- 01_event_contract_lab.md
|   |-- 02_ingestion_quality_lab.md
|   |-- 03_operations_lab.md
|   `-- 04_reconciliation_lab.md
`-- artifacts/
    |-- architecture_decision.md
    |-- gcc_high_findings.md
    `-- runbook.md
```

## 11. Build sequence

1. Resolve the December 7 purpose, duration, attendee list, and calendar
   conflict.
2. Validate the RTI capability path in the Leidos GCC High tenant.
3. Freeze the smallest end-to-end architecture that passes preflight.
4. Build and locally test the synthetic producer independent of its output
   adapter.
5. Build the quality queries and prove count reconciliation.
6. Build one operational visualization with traceable definitions.
7. Build the durable handoff and reconciliation example.
8. Rehearse the full lab with a clean workspace and a non-presenter account.
9. Prepare explicit fallback checkpoints for every tenant-dependent step.
10. Send the final agenda only after the scope and preflight gates pass.

## 12. Evidence notes

- October 6 email: Leidos requested a separate pro-code audience and deeper
  notebook, Spark, and pipeline treatment.
- October 29 and November 10 email: optional topics included tenant access,
  Copilot, governance, and operational readiness.
- November 10 email: Leidos explicitly requested Shortcuts, Mirroring, Direct
  Lake, and Q&A.
- November 17 email and November 18 Teams planning: December 7 at approximately
  1:00 PM ET became the tentative next session window.
- November 17-18 Teams planning: Session 04 preparation was described as
  notebooks, Spark, pipelines, managed private endpoints, and GCC High
  preflight.
- November 19 Teams planning: RTI request 6038020 was assigned for December 7
  and needed reconciliation with the existing pro-code plan.
- Reviewed communications did not establish that RTI superseded Session 04 or
  that both scopes were formally combined.

