# Session 05: Shortcuts, Mirroring and Direct Lake

**Delivery scope:** Carryover topics from the previous session: Shortcuts and
Mirroring, a Direct Lake semantic-model deep dive, and dedicated Q&A.
Tenant enablement, Copilot, governance and operational readiness remain
[optional follow-ups](optional_workshops.md), not extra required modules.

The three-hour delivery includes a ten-minute break and twenty protected
minutes for Q&A. Date, audience and tenant readiness still require confirmation.
The Markdown guides are the editable delivery spine; the presentation and
printable companions below are generated from the Session 05 materials.

## Presentation and printable handouts

| Resource | Format |
| --- | --- |
| [Presentation with speaker notes](presentation/session_05_shortcuts_mirroring_direct_lake.pptx) | PowerPoint / 36 slides, including optional follow-up |
| [Presentation slides](pdf/session_05_shortcuts_mirroring_direct_lake.pdf) | Widescreen PDF |
| [Teaching handbook](pdf/session_05_teaching_handbook.pdf) | Lessons, model contract and answer key |
| [Participant lab workbook](pdf/session_05_lab_workbook.pdf) | Core labs, evidence templates and illustrated optional lab |
| [Presenter delivery guide](pdf/session_05_delivery_guide.pdf) | Timing, preflight and recovery |
| [Optional AdventureWorks lab](pdf/session_05_optional_adventureworks_lab.pdf) | Standalone illustrated handout |

Rebuild after editing the sources or screenshots:

```bash
python lessons/session_05/artifacts/build_materials.py
```

Run from the repository root with the existing publication dependencies
(`python-pptx`, Pillow, WeasyPrint, markdown-it-py and Pygments) installed.
The builder creates only Session 05 outputs. Its slide PDF uses the same
content, line wrapping and layout coordinates as the PowerPoint; it does not
require an Office installation.

**Business question:** Should we reference, replicate or copy existing data,
and how do we expose trusted results through a shared semantic model?

| Start here | Resource |
| --- | --- |
| Presenter | [Delivery guide](delivery_guide.md) and [prerequisites](prerequisites.md) |
| Participant | [Lab setup](labs/README.md) and [scenario/answer key](artifacts/scenario.md) |
| Technical lead | [Capability and delivery record](artifacts/capability_matrix.md) |
| Scope and timing | [Delivery plan](00_delivery_plan.md) |

| Module | Minutes | Lesson | Exercise |
| --- | ---: | --- | --- |
| Opening and scenario | 10 | [Scenario](artifacts/scenario.md) | Record delivery mode |
| Shortcuts | 35 | [Reference versus copy](01_shortcuts.md) | [Lab 1](labs/01_shortcuts_lab.md) |
| Mirroring | 35 | [Replication and source changes](02_mirroring.md) | [Lab 2](labs/02_mirroring_lab.md) |
| Break | 10 | Facilitator checkpoint | No participant work |
| Direct Lake | 70 | [Semantic-model deep dive](03_direct_lake_semantic_models.md) | [Lab 3](labs/03_direct_lake_lab.md) |
| Q&A and follow-up | 20 | [Question and exit guide](04_questions_and_follow_up.md) | [Question register](artifacts/questions_and_actions.md) |
| **Total** | **180** | | |

**Optional additional exercise:** [AdventureWorks: Azure SQL mirroring and
Direct Lake](labs/04_optional_adventureworks_mirroring_direct_lake.md) uses
`ingot` on `crucible-forge` for a sales-model walkthrough and Direct Lake
discussion. Allow 45-60 additional minutes or schedule a separate follow-up.
It does not replace the core scenario or extend the required three-hour
agenda. Confirm the sample schema, source eligibility and actual cloud
support before live execution; AdventureWorks remains read-only by default.

**Readiness boundary:** Lessons, synthetic CSV snapshots, focused DAX and
design-mode exercises are included. The optional AdventureWorks guide adds
source-specific walkthrough instructions, but provisioning and
Government-cloud capability validation are not supplied. Use live
steps only with a rehearsed tenant-specific execution card. CSV snapshots
are inputs and expected results, not Delta tables or evidence of replication.

The former RTI delivery is preserved in [rti_reference/](rti_reference/README.md)
for separate use. Its telemetry exercises are not Session 05 prerequisites.
The [scope crosswalk](customer_topic_build_plan.md) supersedes the earlier
proposal to create a second customer-topic delivery track.
