# Capability and delivery record

Blank template: copy into an approved evidence location; do not publish
customer-specific completions or credentials in the training repository.

Capability states: **verified**, **blocked**, **not tested**, **not in scope**.
Delivery modes: **participant executed**, **presenter demonstrated**,
**prepared evidence reviewed**, **design only**, **blocked**.
A design exercise can be completed while the capability remains not tested.

| Capability | Initial state | Actual evidence / intended identity | Delivery mode | Owner / next test / date |
| --- | --- | --- | --- | --- |
| Shortcut source/format and destination | Not tested | To record | To select | To assign |
| Shortcut baseline/correction and intended-reader access | Not tested | To record | To select | To assign |
| Database mirroring source eligibility and initial load | Not tested | To record | To select | To assign |
| Mirroring update/insert/delete, lag and safe recovery | Not tested | Record each tested operation separately | To select | To assign |
| Curated model-source table contract | Not tested | To record | To select | To assign |
| Exact Direct Lake experience/mode and diagnostics | Not tested | To record | To select | To assign |
| Relationships, measures and baseline/final results | Not tested | To record | To select | To assign |
| Intended-consumer access and approved security tests | Not tested | To record | To select | To assign |
| Source/table/model/report freshness boundaries | Not tested | To record | To select | To assign |

## Per-module execution card

| Required field | Actual value |
| --- | --- |
| Module, cloud, workspace and package snapshot | To record |
| Supported source/version, format, destination and selected experience | To record |
| Approved isolated objects and connection reference | To record without secrets |
| Operator, learner, consumer and source owner roles | To record |
| Rehearsed exact UI/commands and applicable documentation | To attach |
| Baseline, controlled changes and key/value expectations | Use scenario; attach actual checks |
| Observed timings and bounded stop time | To record; no assumed latency guarantee |
| Recovery/reset scope and approved cleanup owner | To record |
| Evidence location and retention | To record |
| Reviewer, rehearsal time and final delivery-mode decision | To record |

## Finding / fallback record

For each unresolved gate, record expected versus observed behavior,
UTC observation time, actual identity role and cloud, bounded reproduction,
approved evidence, impact, fallback and its limitations, owner and next test
date. Separate observation from suspected cause. A failed identity test does
not establish that a feature is unsupported.

Record a mode change when a live step falls back. Alternative copy is not
shortcut validation; scheduled ingestion is not mirroring; an alternative
semantic-model mode is not Direct Lake. An expected-results file is not a
capture of service execution.
