# Session 05 readiness and setup

**Status:** Tenant paths not tested by this package. No delivery sign-off yet.

## Presenter and customer check-in

Check with customer owners 3-5 business days before delivery and reconfirm on
the preceding business day. Confirm the date, audience, three-hour scope,
source owner, Fabric administrator, presenter/backup and evidence location.
Do not inherit the RTI reference package's tentative booking.

Distribute the whole current Session 05 folder through an approved channel.
Verify participant access to Markdown and CSV files; no Python or package
installation is required for the core exercises. Keep the optional RTI
reference out of the participant navigation unless explicitly needed.

## Stage before class

| Module | Required for live delivery | If not ready |
| --- | --- | --- |
| Shortcuts | Supported source/format, isolated destination, approved connection, intended-user read and controlled change rehearsed | Reference/copy decision and snapshot worksheet |
| Mirroring | Supported database source/target, administrator setup, approved change operator, initial load and bounded change test | Change accounting and failure diagnosis worksheet |
| Direct Lake | Supported exact experience and curated Delta tables, prepared model/report, measures, mode evidence and consumer tests | Model design, DAX walkthrough and freshness trace |
| Q&A | Question register and named technical/product follow-up owners | Record unanswered questions without guessing |

Use [capability records](artifacts/capability_matrix.md) for actual paths,
identities, test timestamps, modes and evidence. Verify participant actions
with participant identities, not only an administrator account.

CSV uploads alone do not satisfy the curated-table requirement. The technical
lead must prepare supported physical table representations and compare them
with the [scenario](artifacts/scenario.md). Keep source demonstrations
independent if their integrated route has not been tested.

## Execution cards

The [optional AdventureWorks exercise](labs/04_optional_adventureworks_mirroring_direct_lake.md)
has additional source-specific gates for `ingot` on `crucible-forge`: confirm
AdventureWorksLT tables, eligible Azure SQL tier, managed identity, connection
permissions, approved networking, actual cloud support and mirrored-column
compatibility. Computed columns such as LineTotal must not be assumed to
replicate. It requires a separate rehearsal and additional booked time,
not extra participant setup for the core exercises.

Before any live lab, the technical lead supplies a reviewed card per module:

1. Cloud/workspace, exact source and assigned training target; selected
   product experience and applicable source-specific documentation.
2. Named operator, intended learner/consumer roles and approved connection
   reference without secrets.
3. Exact rehearsed UI/commands, expected baseline, controlled-change steps and
   affected keys; creation versus inspection stated explicitly.
4. Observed timings and a rehearsal-derived stop time; diagnostic checks and
   fallback when that time is reached.
5. Approved reset/recovery, evidence retention and cleanup owner.

No card means design mode, not improvised production provisioning. Generic
lessons here do not replace a source-specific execution card.

## Safety and rehearsal

Use isolated synthetic sources and per-pair targets, or a presenter-owned demo
where shared writes would collide. Only the approved source operator performs
changes. Never grant broad roles to rescue a demo, revoke production access,
store secrets in evidence, or write through a shortcut as an experiment.

Rehearse baseline, each change, model update, intended-consumer result and
safe recovery. For security tests, prepare approved test users and expected
allowed/denied results; presenter workspace access is not a consumer test.
Confirm a source correction can be reset without touching another pair's work.

Record a per-module delivery decision before class. Thirty minutes before
delivery, recheck access, resource state, prepared evidence, backup coverage
and question capture. Failed checks select the agreed fallback; participants
do not spend class installing tools or provisioning missing services.
