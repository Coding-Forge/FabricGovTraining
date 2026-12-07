# Lesson 2: Mirroring and controlled source changes

**Outcome:** Explain the selected replication path and validate changed
business keys, not only counts. **Allocation:** 35 minutes including Lab 2.

## Identify the experience first

This exercise concerns **database mirroring with replication**: an approved
operational source is initially loaded and subsequent supported changes are
replicated into OneLake. Source prerequisites, supported data types, change
behavior, network routes and recovery differ by connector.

Metadata/catalog mirroring can reference existing data through shortcuts.
It is a different mechanism, not evidence that a database replication lab
has run. Do not choose a source or claim Government-cloud support from a
generic commercial feature list.

## Initial load is not the whole story

Before activation, the source owner and administrator verify eligibility,
identity, network path, table selection and isolated training target.
Record initial-load completion separately from ongoing replication health.
The analytical target does not replace source-system ownership or backups.

Observe lag rather than promising instant consistency. Capture source commit
and downstream observation times using a known clock basis; polling only
bounds visibility time and is not an exact service-latency measurement.
The rehearsed execution card sets a stop time and safe recovery owner.

## Change accounting

Use the [scenario ledger](artifacts/scenario.md):

| Stage | Expected change | Rows | Amount |
| --- | --- | ---: | ---: |
| Baseline | Six starting orders | 6 | 700 |
| Update | O102: 200 to 220 | 6 | 720 |
| Insert | O107, South, 60 | 7 | 780 |
| Delete | Remove O106, South, 50 | 6 | 730 |

Apply operations only on an approved synthetic source, only where supported,
and only through its designated owner. Compare keys and values after each
stage. The initial and final counts are both six despite three changes.

Do not transform curated data inside a replication demonstration without
labeling the separate transformation stage. Mirroring makes data available;
business grain, quality rules and semantic modeling still need owners.

## Diagnose without guessing

If the source changed but the target did not, check source commit evidence,
selected table, initial/ongoing state, connector errors, identity/network
checks and actual target values. Preserve evidence before owner-approved retry.
Do not restart a full mirror blindly or label an untested feature unsupported.

Schema evolution, unsupported operations, outages and reinitialization need
separate rehearsals before making support claims. One successful insert
does not prove delete, schema-change or recovery behavior.

Use [Lab 2](labs/02_mirroring_lab.md). A scheduled copy may be a valid
alternative when mirroring is blocked, but must be labeled as copy.

Reference: [Microsoft Learn: Mirroring overview](https://learn.microsoft.com/en-us/fabric/mirroring/overview).
Select its source-specific prerequisites only after the actual source is agreed.
