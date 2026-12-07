# Session 05: Customer-requested topic build plan

**Historical outline:** The customer-topic track is now the main
[Session 05 delivery](../README.md), not a proposed nested `customer_topics/`
folder. Use the [current scope crosswalk](../customer_topic_build_plan.md).
This document preserves the earlier proposal; its file tree and gates are
not the current package status.

**Status:** Proposed outline for implementation, not completed lessons or an
approved customer agenda.  
**Basis:** Latest message in the local `email.txt` thread and the subsequent
Session 05 coverage review.  
**Purpose:** Build the missing Shortcuts, Mirroring, Direct Lake and Q&A
materials, with explicit follow-up plans for the other requested topics.

## 1. Planning direction

Prioritize the customer's stated carry-over needs rather than treating them
as optional additions to an RTI lesson. Recommend a three-hour
**data access, replication and semantic consumption** session:

> When should we reference data, replicate it, or copy it, and how do we
> expose trusted results through a governed semantic model?

This is a proposed customer-topic track, separate from the existing
[RTI delivery plan](00_delivery_plan.md) and telemetry code. Do not silently
replace the RTI commitment, merge both full agendas, or claim that the customer
has approved a date or scope. Confirm whether the new track is the next
Session 05 delivery or a separately scheduled clinic before final packaging.

The email requests Shortcuts, Mirroring, a Direct Lake deep dive and Q&A.
It lists tenant enablement, Copilot, governance and operating readiness as
possible additional topics. It does **not** request RTI.

Retain the current offline producer/quality examples for their separate use.
They are not prerequisites or substitutes for the new customer-topic labs.

## 2. Coverage and priorities

| Priority | Customer topic | Planned output | Delivery placement |
| --- | --- | --- | --- |
| Core | Shortcuts | Decision lesson, guided lab, source-access/freshness evidence | Main three-hour session |
| Core | Mirroring | Source-selection lesson, controlled-change lab, replication evidence | Main three-hour session |
| Core | Direct Lake semantic models | Deep-dive lesson, modeling/consumption lab, mode/access/freshness evidence | Largest main-session block |
| Core | Q&A | Question register, protected discussion time, owned follow-ups | Final main-session block |
| Follow-up | Tenant enablement, identity, licensing and workspace access | Administrator workshop and readiness checklist | Separate 90-minute session requested in email |
| Follow-up | Copilot overview with Q&A | Basic overview, approved synthetic demonstrations, limitation checklist | Separate session; propose 60 minutes, confirm duration |
| Follow-up | Security, network, compliance and governance | Control-boundary workshop and reviewed readiness matrix | Separate 120-minute session requested in email |
| Follow-up | Operational readiness, adoption and support | Pilot-to-service workshop, support/runbook/adoption records | Separate session; propose 90 minutes, confirm duration |

Core lab permission/safety requirements remain prerequisites even though the
broader administration and governance teaching is a later workshop.
Follow-ups are not filler to squeeze into the core session.

## 3. Proposed three-hour core agenda

Use elapsed time until the actual date and start time are confirmed. All demos
and practice are **inside** these allocations; the break is included.

| Elapsed minutes | Minutes | Module | Intended output |
| --- | ---: | --- | --- |
| 0-10 | 10 | Reconnect to Session 03; confirm scenario and verified delivery modes | Shared decision question and capability states |
| 10-45 | 35 | Shortcuts: reference versus copy, ownership and source access | Decision record and lab evidence |
| 45-80 | 35 | Mirroring: source suitability, controlled changes and monitoring | Change/replication evidence or labeled design worksheet |
| 80-90 | 10 | Break and facilitator checkpoint | Confirm remaining delivery mode |
| 90-160 | 70 | Direct Lake deep dive: model, security, freshness and consumption | Semantic-model contract and validated consumer results |
| 160-180 | 20 | Dedicated Q&A, unresolved findings and next actions | Question register with answers or owners/dates |
| **Total** | **180** | | **Three hours including break** |

For each 35-minute module, reserve approximately 20 minutes for teaching/demo/
debrief and 15 minutes for pair practice. For Direct Lake, reserve 45 minutes
for teaching/demo/debrief and 25 for practice. Stage sources, tables and a model
scaffold before delivery; do not spend the deep dive provisioning resources.

If full independent creation takes longer in rehearsal, designate prepared
objects or extend the session by agreement. Inspecting a prepared object must
not be recorded as independently creating it. Do not remove the protected Q&A
block to finish a slow lab.

## 4. Reusable teaching scenario and data

Reconnect to Session 03's synthetic migration/reconciliation workload, rather
than requiring learners to learn the telemetry scenario for unrelated topics.
Use its [synthetic data assets](../../session_03/artifacts/data/) as the starting
point for source contracts and expected reconciliation results.

Prepare two isolated training source representations of the same approved
synthetic business entities:

| Representation | Purpose | Preparation requirement |
| --- | --- | --- |
| Existing approved data location | Shortcut candidate | Verified source type, table/file format, supported target and access route |
| Isolated supported source database | Mirroring candidate | Customer-approved source combination, setup, identity and controlled-change rights |
| Curated analytical tables | Semantic-model source | Stable grain/keys/types and verified compatibility with the selected Direct Lake experience |

Do not assume that raw CSV files, an arbitrary shortcut or any mirrored source
are directly usable by the intended model. Verify the supported table
representation and any required curation first. The two ingestion patterns can
remain separate demonstrations feeding a prepared common model; an unverified
shortcut-to-mirroring-to-model chain is not required.

Preserve the original Session 03 fixtures. If new source formats or change
sequences are needed, create a versioned customer-topic dataset under the new
track with an explicit manifest and expected results.

Define a small, deterministic baseline and an owner-approved insert, update
and delete sequence where the source supports those operations. Record exact
affected keys and expected final business rows, not only counts.
Prepare a correction, stable rerun and cleanup/recovery procedure.
No customer records or production source writes are needed.

## 5. Core lesson and lab outlines

### A. Shortcuts

**Learning outcome:** Explain when referencing existing data is preferable to
copying it and which ownership, access and freshness questions must be answered.

**Lesson outline:** Shortcut purpose and boundaries; reference versus copy;
source/target contract; ownership and source lifecycle; supported source and
format checks; intended identity; observed freshness; downstream usability;
troubleshooting and approved alternatives.

**Guided lab:** Inspect a prepared supported source, create or inspect the
assigned training shortcut, read the synthetic baseline, observe a controlled
source change using the rehearsed route, then verify the intended consumer.
Record actual visibility/freshness behavior rather than assuming it.

**Evidence:** Source/target mapping, authorized access result, baseline and
changed-key observations, freshness notes and the reference-versus-copy
decision. Never include connection secrets.

**Completion check:** Learners can explain what was referenced, who owns the
source and connection, what was actually verified, and when approved copy is
the better choice.

**Fallback:** A labeled architecture/access worksheet and prepared synthetic
evidence. Approved copy may demonstrate an alternative, but does not prove
shortcut capability.

### B. Mirroring

**Learning outcome:** Evaluate a source/target combination and demonstrate
how an authorized source change becomes observable downstream.

**Lesson outline:** Replication responsibility versus shortcut/copy;
source eligibility and prerequisites; identity/network boundaries; initial
load versus ongoing changes; supported change behavior; monitoring/lag;
recovery, schema changes and consumer handoff.

**Guided lab:** Inspect an administrator-prepared isolated source and target.
Capture baseline, perform or observe the approved synthetic change sequence,
monitor the actual state, and compare affected business keys/values with the
source. Record insert/update/delete behavior only where tested and supported.

**Evidence:** Validated source combination, initial-load state, source change
record, downstream key/value results, observed lag and recovery decision.
Set a rehearsal-derived timeout, not an assumed latency guarantee.

**Completion check:** Expected changes are accounted for, or a discrepancy
has an owner and bounded next test. Initial replication is not proof that
all ongoing-change or recovery behaviors work.

**Fallback:** Change-log/reconciliation design and prepared evidence.
Scheduled ingestion is an alternative pattern, not mirroring validation.

### C. Direct Lake semantic-model deep dive

**Learning outcome:** Explain the selected model's serving design and prove
intended-consumer access and freshness with observable results.

**Lesson outline:** Semantic-model responsibilities; Direct Lake versus
Import/DirectQuery decision criteria; source/table eligibility; exact supported
Direct Lake experience in the tenant; relationships and grain; reusable
measures; producer versus consumer permissions; supported row-level security
and test roles; actual model mode; refresh/framing/update behavior for the
selected experience; diagnostics, limitations and approved alternatives.

Do not treat different Direct Lake experiences as interchangeable. Document
the one actually selected and validate its mode and any supported fallback
behavior. Do not prescribe a commercial-cloud feature as Government support.

**Guided lab:** Open a prepared model scaffold over the verified curated
tables; inspect relationships and create or review focused measures; query
the baseline through a report; use intended consumer/test identities; observe
an authorized source correction and the actual steps needed for the report
to show it; record model mode, freshness and access evidence.

For a requested row-level-security demonstration, require separately verified
test roles/identities and expected permitted/denied results. Broad workspace
access by a presenter is not a consumer-security test.

**Evidence:** Model diagram and grain, measure definitions, baseline/corrected
business results, recorded mode, authorized consumer result, denied-access
case where safely approved, and freshness steps/timestamps.

**Completion check:** Learners trace one measure to business rows, explain
the serving choice, and distinguish observed consumer access/freshness from
assumed behavior. A changed report total alone does not prove model mode.

**Fallback:** Model-design exercise and approved captures. If an alternative
model mode is demonstrated, label it as that alternative rather than Direct
Lake success.

### D. Dedicated Q&A

Collect questions before delivery and throughout all three modules. Group by
architecture choice, source/connection, semantic model, permissions, operations
and optional workshop. Answer from verified evidence or identify the next test.

Protect the final twenty minutes. Deliver a register containing question,
answer/evidence or open status, owner, next action and due date. A question that
requires tenant administration or product follow-up is not answered merely
by assigning it to a later workshop.

## 6. Optional workshop outlines

| Workshop | Teaching sequence | Practice / completion evidence |
| --- | --- | --- |
| Tenant enablement, identity, licensing and workspace access (90 minutes) | Tenant/capacity/licensing boundaries; identity and connection ownership; workspace/item/consumer access; least-privilege onboarding | Role-to-action matrix, intended-user checks, onboarding checklist and owned access gaps |
| Copilot overview and Q&A (proposed 60 minutes) | Customer-observed entry point; task fit; actual tenant eligibility/settings and policy; safe synthetic examples; review of generated output; limits and Q&A | One approved use-case demonstration or design exercise, human-review checklist and verified-versus-unverified capability record |
| Security, network, compliance and governance (120 minutes) | Source-to-consumer trust boundaries; scoped identities; approved network paths; data handling/retention; audit and governance responsibilities; cloud-specific capability checks | Reviewed boundary diagram, responsibility/control matrix, evidence gaps and remediation owners |
| Operational readiness, adoption and support (proposed 90 minutes) | Pilot acceptance; service ownership; monitoring and incident handling; change/release/recovery; support escalation; adoption/enablement and handoff | Pilot-exit checklist, operating runbook, escalation ownership and adoption actions with review dates |

The email says Copilot has appeared in the customer tenant. Treat that as a
customer observation, not proof of every Copilot workload, identity or policy
configuration. Validate only the experience chosen for the workshop.

Do not replace a compliance assessment with a training completion claim.
No workshop authorizes changes to production security or networking.

## 7. Deliverable structure

Build a distinct folder so learners cannot mistake RTI labs for customer-topic
labs. The following are **planned files**, not existing links or deliverables:

```text
lessons/session_05/customer_topics/
  README.md
  prerequisites.md
  delivery_guide.md
  01_shortcuts.md
  02_mirroring.md
  03_direct_lake_semantic_models.md
  04_questions_and_follow_up.md
  labs/
    README.md
    01_shortcuts_lab.md
    02_mirroring_lab.md
    03_direct_lake_lab.md
  artifacts/
    data/                         Versioned synthetic inputs and expected rows
    source_change_plan.md          Approved baseline/change/recovery sequence
    semantic_model_contract.md     Grain, relationships, measures, mode and access
    capability_matrix.md           Core-track validation states, not RTI states
    questions_and_actions.md       Dedicated Q&A register
    sql/                          Only selected-source/target-specific scripts
    dax/                          Focused measures with expected business results
  optional/
    01_tenant_identity_licensing_access.md
    02_copilot_overview.md
    03_security_network_compliance_governance.md
    04_readiness_adoption_support.md
```

Reuse the shape of the existing [architecture](artifacts/architecture_decision.md),
[findings](artifacts/gcc_high_findings.md) and [runbook](artifacts/runbook.md)
templates, but create core-track records with Shortcuts/Mirroring/Direct Lake
as selected scope. The current RTI findings template marks those out of scope;
do not reuse those default states unchanged.

Do not create generic SQL, source provisioning or connection scripts before
the supported source/target has been selected. Add code only to support the
approved baseline/change/validation workflow, not to manufacture demos of
unsupported features. No live connector changes are part of this planning task.

The final presenter guide should be the initial delivery spine. Produce a
deck and participant PDFs only after scope and lesson/lab content stabilize;
check generated navigation/layout before customer distribution.

## 8. Build sequence and actual dependencies

Documentation outlines and deterministic data work can proceed before tenant
validation. Live instructions and claims cannot.

| ID | Build action | Prerequisite | Done when |
| --- | --- | --- | --- |
| P1 | Confirm core-track scope, audience, date, duration and RTI/clinic placement | Customer decision | Approved scope record and optional-workshop boundaries exist |
| P2 | Draft three core lessons, Q&A register and optional workshop outlines | This outline | Every email topic maps to an outcome, exercise and evidence |
| P3 | Select supported source/target/model experience; prepare capability matrix | P1 | Actual-cloud combinations, identities, owners and fallback states are recorded |
| P4 | Freeze synthetic baseline, change sequence and independent expected rows | P2 | Versioned inputs/manifest and row-level expectations are reproducible |
| P5 | Validate shortcut and mirroring paths on isolated training targets | P3, P4 | Intended-user/source-change checks pass or blockers are recorded |
| P6 | Validate curated model source, selected Direct Lake mode, consumer access and freshness | P3, P4; P5 only if model depends on those outputs | Tested model evidence or explicit alternative/design mode exists |
| P7 | Write executable core labs and safe recovery instructions | P5, P6 | Commands/screens/steps match tested behavior; creation versus inspection is explicit |
| P8 | Integrate three-hour delivery guide, prepared evidence and participant package | P1, P2, P7 | Timing, resource crosswalk and per-module fallbacks are complete |
| P9 | Rehearse full baseline/change/recovery flow with intended learner and consumer identities | P8 | Correct results, access states and lab runtimes fit the agenda |
| P10 | Check customer readiness 3-5 business days before delivery; reconfirm preceding day | P9 | Presenter records ready/not-ready or approved modified delivery |

P2 can start now without expanding RTI code. P4 can proceed as an offline
preparation branch. A failed P5 does not block a separately verified model
scaffold in P6, but it blocks claiming an integrated end-to-end route.
If a tenant gate fails, write a design-only lab and record that approved
modified mode rather than marking the execution gate passed.

Develop optional workshops independently once their scope, audience and
required capability gates are agreed. Do not make their complete implementation
a prerequisite for delivering the core session.

## 9. Validation and acceptance

| Area | Required check |
| --- | --- |
| Planning coverage | All seven email topic groups have explicit core/follow-up placement and deliverables |
| Synthetic assets | Baseline and each change/recovery produce independently expected keys and values; originals remain unchanged |
| Shortcuts/Mirroring | Actual source combination, intended identity, baseline/change result and observed freshness/lag are recorded |
| Semantic model | Grain/relationships/measures, actual mode, intended-user access and changed-source report results are explained |
| Safety/recovery | No production writes, broad permission workaround or uncontrolled target deletion; retry scope and owner are explicit |
| Delivery package | Local links resolve; timing totals 180 minutes; Q&A remains protected; planned/live/design content is labeled |
| Rehearsal | Clean run and safe recovery under intended identities, not presenter-only success |

Use **participant executed**, **presenter demonstrated**, **prepared evidence
reviewed**, **design only**, and **blocked** per module. Capability states are
**verified**, **blocked**, **not tested**, and **not in scope**.
Offline checks do not verify Government-cloud support.

Before sharing, exclude `email.txt`, completed customer-specific records,
credentials and internal planning correspondence from the customer/public
package. Keep approved evidence in the agreed customer location.

## 10. Decisions to resolve before final implementation

Record these in P1/P3 rather than making silent assumptions:

| Decision | Working recommendation / required input |
| --- | --- |
| Next delivery purpose | Core customer topics in a separate three-hour track; confirm relationship to RTI |
| Date/time and presenter coverage | Confirm actual hold and any conflict; old email dates are not a new booking |
| Audience and lab mode | SQL/Power BI practitioners plus source/Fabric administrator support; confirm attendees and hands-on readiness |
| Shortcut source | Select only an approved source/type/format combination verified in GCC High |
| Mirroring source | Select a supported isolated source; identify provisioning and controlled-change owner |
| Direct Lake experience | Validate supported model/source/mode and actual consumer identities before writing exact lab steps |
| Existing versus new model | Prefer a prepared scaffold with focused learner edits; confirm customer objective |
| Optional sessions | Preserve email's 90/120-minute requests; confirm proposed Copilot/readiness durations and priority |
| Evidence and retention | Approved distribution/evidence location, package snapshot and cleanup owner |

**Next application step:** Draft P2's core lessons and workshop outlines, then
prepare P4's versioned scenario contract. Keep live lab implementation gated
on P1/P3 and actual tenant evidence.
