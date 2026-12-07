# Session 05 presenter delivery guide

**Working topic:** Real-time decisions and reconcilable telemetry  
**Tentative slot:** December 7, 2026, 1:00-4:00 PM ET  
**Audience:** Pro-code developers with SQL/Power BI context; confirm attendees  
**Status:** Offline foundation ready for rehearsal; scope and GCC High paths
not signed off. This is not a confirmed customer agenda.

## 1. Delivery approach and boundaries

Deliver one story: **Can operations trust timely fleet readings, and can
analytics reconcile the same accepted events into durable history?**

Explain one decision, demonstrate the smallest tested step, hand pairs a
bounded exercise, inspect evidence, then transition. Use the linked lessons
as references rather than reading each document aloud.

The first implementation provides a deterministic producer, local quality
checker, expected results and tests. Labs 1-2 can be executed locally. Labs
3-4 are metric/reconciliation design exercises unless a separately developed
tenant path has passed preflight. No live adapter, KQL pack, visual or durable
notebook is included. No deck or PDFs are supplied in this build.

Say the mode plainly at opening and again at each changed boundary:

> We are using the path that passed our readiness checks. Local file replay
> proves the event contract and quality results, not live streaming in GCC
> High. We will distinguish execution, prepared evidence and design work.

Do not re-teach all Session 04 notebook material. Keep Shortcuts, Mirroring,
Direct Lake and broader Q&A in their separate clinic. If the customer requires
that clinic here, approve a revised agenda rather than compressing all topics
into the RTI labs. Replacing the final 35 minutes removes reconciliation,
operations and exit outcomes and must be recorded as such.

## 2. Resource map and staging

| Resource | Use |
| --- | --- |
| [Original plan](00_delivery_plan.md) | Scope decisions, tentative date and validation backlog |
| [Prerequisites](prerequisites.md) | Customer setup and readiness sign-off |
| [Lab setup](labs/README.md) | Pair assignments, safe commands, evidence and rerun |
| [Contract lesson](02_event_contract_and_producer.md) / [code guide](code/README.md) | Schema, switches, rule precedence and CLI |
| [Answer key](artifacts/expected_results.md) | Debrief and recovery; not tenant proof |
| [Architecture](artifacts/architecture_decision.md), [findings](artifacts/gcc_high_findings.md), [runbook](artifacts/runbook.md) | Copy blank templates into approved evidence location |
| [Session 04 quality lab](../../session_04/09_realistic_data_lab.md) | Reusable engineering patterns only, not Session 05 execution |

Distribute the entire Session 05 folder and selected Session 04 references
through an approved customer-accessible location. Record the package snapshot,
test access as a participant, and retain relative paths. Do not direct learners
to the Session 03 v1.0.0 release as this session's package.

Before class, open the guide, contract, current lab, terminal/editor, blank
records and prepared local evidence. Open tenant screens only for selected
verified steps. Use a fresh presenter run folder; keep recovery evidence separate.

## 3. Roles and readiness gate

Assign presenter, customer technical/lab lead, timekeeper/evidence collector,
findings owner and backup. One person may hold multiple roles, but the
2:00-2:30 tentative conflict requires explicit resolution or a backup owning
that entire block, including contract-lab handoff and quality module.

At the **3-5-business-day customer check-in** verify scope, audience, synthetic
data approval, access, local tests and per-module mode. Reconfirm the preceding
business day. For hands-on tenant delivery, require the actual user identity,
connector, query, visual, handoff and clean-run evidence, not administrator-only
success. Record open gates and owners in the runbook.

Thirty minutes before delivery:

1. Confirm mode, assigned folders/targets and customer evidence access.
2. Verify Python, tests, default raw/quality results and safe rerun protection.
3. Check any selected tenant path and its finite-run timing under intended
   identities; do not provision new services during class.
4. Confirm backup handoff, time warnings and findings capture.
5. Use prepared local evidence if a path fails; label it accurately.

An expected-result document is not a capture of service execution. An
unvalidated notebook fallback stays a design exercise.

## 4. Candidate three-hour run of show

Elapsed timing is authoritative; ET times apply only if the tentative hold is
confirmed. The original plan's ten-minute break is included, not added.

| ET | Elapsed | Module / primary resource | Teach/demo/debrief | Practice |
| --- | --- | --- | ---: | ---: |
| 1:00-1:15 | 0-15 | Goals, boundaries, readiness / runbook | 10 | 5 |
| 1:15-1:35 | 15-35 | [Decision framework](01_realtime_decision_framework.md) / architecture | 10 | 10 |
| 1:35-2:10 | 35-70 | [Contract/producer](02_event_contract_and_producer.md) / Lab 1 | 20 | 15 |
| 2:10-2:40 | 70-100 | [Ingestion/quality](03_ingestion_and_quality.md) / Lab 2 | 15 | 15 |
| 2:40-2:50 | 100-110 | Break and facilitator checkpoint | 0 | 0 |
| 2:50-3:20 | 110-140 | [Operational metrics](04_query_and_operations.md) / Lab 3 | 15 | 15 |
| 3:20-3:40 | 140-160 | [Durable reconciliation](05_durable_reconciliation.md) / Lab 4 | 8 | 12 |
| 3:40-3:55 | 160-175 | [Operations/findings](06_operations_and_gcc_high_findings.md) | 5 | 10 |
| 3:55-4:00 | 175-180 | [Exit review](07_exit_review.md) | 0 | 5 |
| **Total** | **180** | **Including 10-minute break** | **83** | **87** |

Give a two-minute warning before each practice ends. Take one result and one
blocked item rather than waiting for all pairs. Record incomplete work honestly.
Do not move extended troubleshooting into the break or overrun the session.

## 5. Opening and architecture: 0-35 minutes

**0-10:** State the business question, scope, actual modes, synthetic data and
readiness. Have the technical lead identify remaining capability gates without
turning the opening into first-time provisioning.

**10-15 practice:** Pairs enter assigned run/targets, evidence location,
environment and current mode into the runbook. If setup is blocked, pair with
a ready learner or select presenter evidence and record that state.

**15-23 explain:** Contrast a daily reconciliation with a time-sensitive fleet
action. Draw responsibilities, not unverified product promises. Ask what delay
would prevent a useful response and who owns that response.

**23-33 practice:** Complete the architecture record: event grain, freshness,
batch alternative, chosen boundary map and revisit condition.
**33-35 debrief:** Take one requirement-based decision.

**Exit gate:** Architecture separates assumptions from verified components.
**Transition:** "We chose an action and freshness need. Now define what one
reading means and what happens when the source repeats or breaks its contract."

## 6. Contract and producer: 35-70 minutes

**35-45 explain:** Work through the nine fields, physical attempts versus
unique readings, primary-reason precedence, validity versus operating range,
and simulated versus actual arrival clocks.

**45-53 demonstrate:** Predict the first twenty lines, run a default producer
in a fresh folder, inspect lines 1-7. Show duplicate replay and late timestamps.
Do not edit raw data or send it to an unverified endpoint.

**53-68 practice:** Hand off to [Lab 1](labs/01_event_contract_lab.md).
Pairs generate default sixty and changed late-only twenty-record files,
record parameters and predictions, then identify fault lines.
**68-70 debrief:** Ask whether file pacing measures service throughput (no).

**Backup handoff at 2:00 if needed:** At minute 60, the backup inherits Lab 1
practice (eight minutes plus two-minute debrief), pair status, current raw path,
default seed/count and unresolved findings. They own Lab 2 through 2:30;
the returning presenter must not reset learner progress.

**Exit gate:** Preserved raw input and explicit timestamp/identity contract.
**Recovery:** Use pre-generated local raw input and mark prepared evidence.
**Transition:** "Every physical attempt must be accounted for, including
replays and invalid readings."

## 7. Quality: 70-100 minutes

**70-78 explain:** Write raw = accepted + rejected. Distinguish transport
receipt from file production and overlapping flags from disjoint primary
reasons. Reuse Session 04's whole-batch and quarantine principles.

**78-83 demonstrate:** Run the local checker, open summary and trace one reject.
For a selected verified live path, show actual receipt and clock mapping using
already-rehearsed instructions instead; local receipt is not a live fallback
success.

**83-98 practice:** [Lab 2](labs/02_ingestion_quality_lab.md).
Pairs verify 60/48/12, trace four records, and check late-only input.
**98-100 debrief:** Ask why `48 + 12 + 3 duplicates` is wrong.

**Exit gate:** Whole-input totals and reasons agree; execution mode recorded.
**Recovery:** Keep failing output and use prepared local classification. Log
the blocker; do not change thresholds or expected counts to hide a mismatch.

## 8. Break and checkpoint: 100-110 minutes

Give participants the full ten-minute break. The facilitator records issues
and confirms query/visual and reconciliation mode. Activate the agreed fallback
before restart if tenant readiness has changed. Do not ask learners to provision
missing resources during the break.

## 9. Operational metric: 110-140 minutes

**110-120 explain:** Define grain, accepted population, source clock,
denominator, threshold, freshness and action owner.
**120-123 show:** Inspect baseline 5/5/4 out-of-range readings or 13.875-second
site means. If preflighted, show the real saved query/visual and refresh.

**123-138 practice:** [Lab 3](labs/03_operations_lab.md).
Default: pairs specify a metric and sketch a view with last-update and quality
indicators. Live: use only the prepared tenant instructions and intended-user
access. **138-140 debrief:** Contrast fourteen readings with three devices.

**Exit gate:** Traceable metric and honestly labeled sketch or executed visual.
**Recovery:** Static design/answer-key inspection, not a live dashboard claim.
**Transition:** "Operational windows can change. Durable history needs a
comparison scope that both systems can agree on."

## 10. Reconciliation: 140-160 minutes

**140-148 explain/show:** Define half-open event window, separate arrival
cutoff, quality parity, duplicate scope and revision policy. Explain 48 rows
in the full window versus 44 after a midnight start. The excluded rows include
three late readings and the first out-of-order-only reading.

**148-160 practice/debrief:** [Lab 4](labs/04_reconciliation_lab.md).
Pairs classify hypothetical missing/extra/changed events and write a late
revision policy. If a separate tenant route was developed and rehearsed, use
its identical-window exports and actual bidirectional key/value comparison.
Do not describe the worksheet as an executed notebook or durable transfer.

**Exit gate:** Scope and mismatch taxonomy, or actual comparison evidence
where executed. Equal counts alone do not satisfy reconciliation.

## 11. Operations and exit: 160-180 minutes

**160-165 explain:** Select one failure scenario: delayed receipt, rising
schema rejects, stale visual, or equal totals with mismatched IDs. Model the
last-successful-stage investigation and owner-approved bounded retry.

**165-175 practice:** Pairs complete one runbook incident and one finding:
confirmed observation, suspected cause, fallback limit, owner and next-test
date. Use a hypothetical scenario when no actual fault was observed; do not
invent a GCC High product failure.

**175-180 exit:** Review the six-row ledger in [Lesson 7](07_exit_review.md).
Each pair reports one learned rule and one open gate. Assign owners/dates to
unresolved scope/capability work. Save records in the approved location.

**Delivery completion is not tenant readiness:** Local producer/quality can
pass while live ingestion, KQL, visualization and durable handoff remain open.
Keep those distinctions in the customer handoff.
