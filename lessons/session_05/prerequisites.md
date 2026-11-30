# Session 05: Mandatory pre-delivery setup

**Owners:** Presenter, customer coordinator, Azure/Fabric administrators, and
lab facilitator. **Readiness:** Not yet signed off.

Complete setup before delivery day. The presenter must check with customer
owners **3-5 business days beforehand** and reconfirm on the preceding business
day. Sending a checklist is not readiness verification.

## 1. Confirm the engagement

Resolve the [original scope gate](00_delivery_plan.md#5-scope-decision-gate):
RTI versus Session 04 purpose, three-hour duration, named audience, synthetic
data approval, delivery ownership, and carry-over clinic. Confirm whether the
tentative December 7, 1:00-4:00 PM ET hold is approved and resolve the
2:00-2:30 conflict or assign a backup for that complete block.

The documents use RTI as a working assumption. They do not establish customer
approval. Do not send a final agenda until scope and delivery mode are agreed.

## 2. Prepare the package and local path

Record the repository commit/package snapshot and distribute the entire
Session 05 folder. Include Session 04 references if notebook fallback is
selected. Test customer access to the distribution and evidence locations.
Do not depend on externally shared recordings.

For each pair and presenter:

1. Provide an approved Python 3.9+ environment or a presenter machine for a
   clearly labeled guided demonstration. No third-party Python packages are
   required.
2. Confirm a writable isolated rehearsal folder. Run the commands in
   [lab setup](labs/README.md), and compare the default answer key.
3. Verify the tests pass and both raw and classified files are readable.
4. Check that rerunning into existing paths fails safely. Allocate a fresh
   folder per run, never overwrite another pair's evidence.
5. Stage a baseline produced by the actual scripts as recovery evidence.
   Label it local execution, not tenant execution.

Participant Python availability is not assumed. If policy prevents it, choose
presenter demonstration with participant prediction/classification. Do not
install unapproved tools during class.

## 3. Validate the optional tenant path

**No reviewed evidence proves the RTI end-to-end path in GCC High.** The
customer technical lead must supply actual resource names, identities, paths,
and approved evidence. Commercial-cloud docs or administrator-only tests are
not substitutes.

Use [the findings template](artifacts/gcc_high_findings.md) for each capability:

| Gate | Required rehearsal under intended identity | If not ready |
| --- | --- | --- |
| Workspace/capacity/item creation | Sign in, create and reopen required training item | Offline decision/quality exercises |
| Ingestion and connector | Send finite synthetic input; preserve payload, receipt times, IDs and counts | Local JSONL replay, explicitly not live |
| Query | Saved query returns contract-typed rows, rejects, duplicates, and latency | Local classification; prepared metric worksheet |
| Visualization | Intended user opens visual, sees verified refresh and traceable metric | Static answer-key review and visual design |
| Durable handoff | Same bounded input/window reaches isolated analytical target | Reconciliation design only |
| Orchestration/monitoring | Approved execution identity runs, observes and retries finite workload | Owner-approved manual local run |

For any selected live path, prepare its reviewed adapter/query implementation
and instructions **before class**. Those are not provided in this offline
build. If unavailable, select the fallback in advance; do not improvise
endpoints, KQL, or exports during delivery.

Allocate an isolated training target per pair and a presenter target. Agree
source-system/event identity scope, ingestion mapping, actual service receipt
field, accepted/rejected retention, access and cleanup owner. Verify capacity,
network, connection permissions, and consumer access without granting broad
administrator privileges. Do not change production networking or security.
Keep credentials only in approved managed connections, not code or evidence.

## 4. Prepare the notebook/SQL alternative honestly

Reuse Session 04's [survival guide](../session_04/notebook_survival_guide.md) and
[quality patterns](../session_04/09_realistic_data_lab.md), not its dataset
counts or fixed `s04_lab_` tables. Session 05 has a different contract.

A Fabric notebook/SQL path requires its own approved mapping, isolated targets,
quality parity check, and access rehearsal. This build does not include that
implementation. If it has not been developed and tested, use **local
classification plus reconciliation design**, not a claim of notebook execution.
Do not execute Session 04 setup/publication scripts against Session 05 data.

## 5. Readiness sign-off

| Item | Decision / actual evidence | Owner / due date |
| --- | --- | --- |
| Purpose, duration, audience, conflict, clinic | Unconfirmed | To assign |
| Package snapshot and customer access | Not verified | To assign |
| Pair and presenter local rehearsal | Not verified | To assign |
| Tenant capability gates selected for delivery | Not verified | To assign |
| Per-module live/demo/offline/design mode | Not selected | Presenter |
| Recovery evidence and escalation contacts | Not prepared | To assign |
| Evidence retention and safe cleanup | Not agreed | Customer owner |

Choose hands-on only for tested participant paths; presenter demonstration
only for tested presenter paths. Otherwise agree offline/design delivery.
Record the decision, reviewer, date and limitations in the
[runbook](artifacts/runbook.md). On delivery day perform a short access and
target check, not first-time provisioning.
