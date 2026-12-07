# Session 05 delivery plan

## Scope decision

Use the carryover topics in the local `directions.txt` as the main delivery:
Shortcuts and Mirroring, a Direct Lake semantic-model deep dive, and Q&A.
The local file is planning input, not a participant dependency.

The RTI package has moved to [rti_reference/](rti_reference/README.md).
Its tentative booking and unconfirmed RTI assumptions do not establish this
session's date, scope approval or capability readiness.

## Outcomes and agenda

| Elapsed | Minutes | Outcome |
| --- | ---: | --- |
| 0-10 | 10 | Agree on the scenario, evidence states and delivery boundaries |
| 10-45 | 35 | Choose reference versus copy; explain shortcut access and lifecycle |
| 45-80 | 35 | Explain database replication; account for controlled source changes |
| 80-90 | 10 | Break and facilitator readiness checkpoint |
| 90-160 | 70 | Explain and inspect Direct Lake serving, modeling, security and freshness |
| 160-180 | 20 | Answer questions or assign evidence-based follow-ups |
| **Total** | **180** | **Includes break and protected Q&A** |

Use the [presenter guide](delivery_guide.md) for demonstrations, practice,
handoffs and recovery. Do not trade the Q&A allocation for unfinished labs.

## Boundaries

Core examples use the [synthetic order scenario](artifacts/scenario.md).
Reference, replication and semantic consumption can use separately prepared
objects; a shortcut-to-mirroring-to-model chain is not required.

The model exercise uses a prepared scaffold so the deep dive is about
relationships, measures, serving behavior, consumer permissions and freshness,
not installing tools or provisioning sources.

All seven topic groups map to [core materials or follow-ups](customer_topic_build_plan.md).
The 90-minute access and 120-minute governance workshops remain separate.
Copilot and operational-readiness durations have not been agreed.
No production changes, performance guarantees or compliance assessment are included.

## Before confirming delivery

Confirm date/time, audience, facilitator coverage, hands-on versus demonstration
mode, supported source combinations, Direct Lake experience, intended
identities and approved evidence location. Record each module as participant
executed, presenter demonstrated, prepared evidence reviewed, design only or
blocked. Capability states are separate: verified, blocked, not tested or
not in scope.

If a tenant path is unavailable, deliver its included design exercise and say
so. A different ingestion or semantic-model mode is an alternative, not proof
that the requested feature worked. Follow [prerequisites](prerequisites.md)
before sending a final customer agenda.
