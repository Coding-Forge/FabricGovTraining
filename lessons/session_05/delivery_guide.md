# Session 05 presenter delivery guide

**Story:** Reference or replicate existing business data, then serve trusted
measures through a governed semantic model.
**Scope:** Shortcuts, Mirroring, Direct Lake deep dive and dedicated Q&A.
**Schedule:** Three hours; actual booking and audience to be confirmed.

Complete [readiness](prerequisites.md), stage the
[scenario](artifacts/scenario.md), and open the
[capability record](artifacts/capability_matrix.md) and
[question register](artifacts/questions_and_actions.md).
Use Markdown as the delivery spine. Do not route participants into RTI labs.
Use the [PowerPoint](presentation/session_05_shortcuts_mirroring_direct_lake.pptx)
or [slide PDF](pdf/session_05_shortcuts_mirroring_direct_lake.pdf) for projection.
Distribute the [participant workbook](pdf/session_05_lab_workbook.pdf) and
[teaching handbook](pdf/session_05_teaching_handbook.pdf) as handouts.
Slides 25-35 are the optional AdventureWorks follow-up, not additional
required content inside the core three hours.

## Run of show

| Elapsed | Minutes | Module | Explain/demo/debrief | Practice |
| --- | ---: | --- | ---: | ---: |
| 0-10 | 10 | Opening and scenario | 10 | 0 |
| 10-45 | 35 | Shortcuts | 20 | 15 |
| 45-80 | 35 | Mirroring | 20 | 15 |
| 80-90 | 10 | Break | 0 | 0 |
| 90-160 | 70 | Direct Lake | 45 | 25 |
| 160-180 | 20 | Q&A and owned follow-ups | 20 | 0 |
| **Total** | **180** | | **115** | **55** |

Practice is included, not extra time. Give two-minute warnings; protect both
the full break and final Q&A. Collect questions throughout without allowing
unbounded troubleshooting to displace the deep dive.

## Opening: 0-10

Reconnect to the previous reconciliation work: source data can be referenced,
replicated or copied, but consumers still need consistent business definitions.
Introduce the six synthetic orders, baseline total 700 and final total 730.
Explain that snapshots are expected states, not proof of tenant execution.

State actual mode per module. Say explicitly when a live feature is untested:
"We can work through the design and expected results; this does not establish
that the feature is available in this Government tenant."

## Shortcuts: 10-45

**10-20 teach:** Use [Lesson 1](01_shortcuts.md). Draw shortcut path versus
target path, ownership and the consumer's access route. Contrast reference,
replication and a scheduled copy. Explain Files versus table usability.

**20-28 demonstrate:** On the rehearsed execution card, inspect the source
and shortcut, identify the connection/identity without exposing secrets,
read baseline and show how the approved source correction becomes visible.
Otherwise compare the supplied snapshots and draw the route as design only.

**28-43 practice:** [Lab 1](labs/01_shortcuts_lab.md). Pairs record the choice,
baseline/correction observations and lifecycle/access failure diagnosis.
**43-45 debrief:** Ask what survives if a source owner removes the target.
Transition: "Referencing existing storage is different from continuously
replicating changes from an operational database."

## Mirroring: 45-80

**45-55 teach:** Use [Lesson 2](02_mirroring.md). Explain database replication,
initial versus ongoing load, source eligibility, identity/network boundaries
and observed lag. Distinguish metadata mirroring where relevant.

**55-63 demonstrate:** Inspect the prepared database mirror and baseline.
Only the designated source owner applies the insert/update/delete sequence.
Record each expected key/value change, actual state and observation times.
Without a tested path, use the change ledger as an explicit worksheet.

**63-78 practice:** [Lab 2](labs/02_mirroring_lab.md). Account for the final
six rows and diagnose an unchanged count with stale values.
**78-80 debrief:** Equal counts do not prove replication correctness.

## Break: 80-90

Give the full ten minutes. Facilitators confirm the staged semantic model,
consumer identities and update demonstration. If a check fails, select design
mode before restarting; do not ask learners to fix permissions during break.

## Direct Lake deep dive: 90-160

**90-103 serving architecture:** Use [Lesson 3](03_direct_lake_semantic_models.md).
Draw Delta storage, semantic model and report. Contrast Import, DirectQuery
and Direct Lake, including memory, upstream preparation and capacity limits.
Distinguish Direct Lake on OneLake from Direct Lake on SQL.

**103-113 model design:** Open the prepared scaffold or
[model contract](artifacts/semantic_model_contract.md).
Inspect grain, keys, one-to-many relationship, filter direction and measures.
Predict North 420 / South 280 before opening a visual.

**113-123 evidence demonstration:** Show selected mode and connection,
baseline report, intended-consumer access and approved security test.
Trace source correction through source visibility, framing/model update and
report requery. Final report should be North 440 / South 290.
Record actual steps; do not imply that changing a CSV updates Direct Lake.

**123-148 practice:** [Lab 3](labs/03_direct_lake_lab.md). Pairs review measures,
trace a region filter, reason about security and build a freshness timeline.
Use execution cards for live edits; otherwise complete the model worksheet.

**148-155 diagnostics:** Debrief source correct/report stale, unexpected
DirectQuery fallback on the SQL experience, and presenter-versus-consumer
access. Do not assert SQL fallback for the OneLake experience.
**155-160 synthesis:** Each pair explains its serving choice, one metric,
one freshness boundary and one verified fact versus open capability gate.

## Dedicated Q&A and close: 160-180

Use [Lesson 4](04_questions_and_follow_up.md). Spend approximately fifteen
minutes answering collected questions and five assigning unresolved actions
and checking outcomes. Optional workshop questions are welcome; scheduling
a workshop is not itself an answer.

Capture question, answer/evidence or open status, owner, next action and date.
Close with the reference/replicate/copy choice and model/access/freshness
evidence. Record what was actually executed and preserve incomplete gates.

## Optional AdventureWorks follow-up

For a separate follow-up or extra booked time, use the
[optional AdventureWorks walkthrough](labs/04_optional_adventureworks_mirroring_direct_lake.md)
to connect Azure SQL mirroring to a realistic sales model and Direct Lake
conversation. Allocate 45-60 additional minutes; do not displace the break,
core labs or protected Q&A. Rehearse `ingot` on `crucible-forge` separately
and retain the core scenario's independent answer key.

## Recovery rules

Use each execution card's bounded timeout. Preserve the observed failure,
switch to prepared evidence or design mode and record that switch.
Approved copy is not shortcut success; scheduled ingestion is not mirroring;
Import/DirectQuery is not Direct Lake. Do not delete/recreate shared objects
or change production security to finish a demonstration.

After delivery, save the package snapshot, completed records and owned actions
in the approved location. Do not commit tenant-specific records or internal
correspondence to the public training package.
