# Session 05 lab setup and evidence

Start with [prerequisites](../prerequisites.md). The core exercises require
only the supplied Markdown and CSV files for design mode; no code execution,
Fabric account or Python installation is needed for that mode.
For printing, use the [participant workbook](../pdf/session_05_lab_workbook.pdf)
or the separate [optional AdventureWorks handout](../pdf/session_05_optional_adventureworks_lab.pdf).
Keep the source package alongside the PDFs for CSV and DAX assets.

| Exercise | Practice time | Evidence |
| --- | ---: | --- |
| [Shortcuts](01_shortcuts_lab.md) | 15 minutes | Reference/copy decision, access route and correction trace |
| [Mirroring](02_mirroring_lab.md) | 15 minutes | Key/value change ledger and bounded failure diagnosis |
| [Direct Lake](03_direct_lake_lab.md) | 25 minutes | Model contract, measures, consumer and freshness checks |

An [optional AdventureWorks mirroring and Direct Lake walkthrough](04_optional_adventureworks_mirroring_direct_lake.md)
adds 45-60 minutes outside the core agenda. It uses Azure SQL database
`ingot` on `crucible-forge`, with schema discovery, read-only SQL baseline
checks and a small sales model. Its expected results come from the actual
sample database, not the six-order CSV answer key. Live execution requires
its source-specific preflight and a rehearsed execution card.

Use the [scenario](../artifacts/scenario.md) and its CSV snapshots.
Read the answer key after making predictions.
Save a separate copy of the blank [capability record](../artifacts/capability_matrix.md),
[model contract](../artifacts/semantic_model_contract.md) and
[question register](../artifacts/questions_and_actions.md) in the approved
evidence location. Do not edit shared source fixtures or commit completed
tenant records.

## Select mode per module

Record participant executed, presenter demonstrated, prepared evidence
reviewed, design only or blocked. Capability verified/blocked/not tested/not
in scope is a separate field. Offline arithmetic does not verify Fabric.

Live work requires the technical lead's rehearsed execution card with actual
targets, exact source-specific steps, operator/consumer roles, expected
results, bounded stop time and safe recovery. If no card is available, follow
the included worksheet instead. Never substitute guessed connector commands.

Inspecting a prepared object is not independently creating it. A presenter
demonstration is not participant execution. Switching modes mid-module is
valid when recorded with the remaining gate.

## Safe reruns

The source owner stages a separate synthetic baseline for each independent
module or pair. Only that owner applies changes; other participants observe.
Reset only assigned objects using the reviewed card. Do not delete shared
sources, mirrors, models or shortcut targets. If reset is not approved,
inspect prepared evidence rather than attempting a second write sequence.
