# Lesson 1: When real time earns its place

**Outcome:** Justify freshness and operational action before selecting tools.
**Exercise:** [Architecture decision record](artifacts/architecture_decision.md).

The fleet emits telemetry that an operator may need quickly; analysts also
need reconcilable history. These are two requirements, not automatically two
products. Start with: **What action becomes worse if this reading arrives in
tomorrow's report rather than within the agreed interval?**

| Need | Scheduled batch may suffice | A real-time path may add value |
| --- | --- | --- |
| Daily migration comparison | Complete snapshots and explainable exceptions | Only if an operational action cannot wait |
| Fleet monitoring | Daily trends and historical reporting | Timely investigation of device excursions |
| Durable reporting | Stable, versioned aggregates | Needs a handoff from changing operational windows |

Ask the customer to specify freshness, event volume, outage tolerance, retention,
response owner and cost constraints. A proposed freshness target is not a
measured SLA, and this 60-row rehearsal is not performance sizing.

## Reference responsibilities

```text
Synthetic producer -> immutable raw landing -> quality and identity checks
  -> operational query/visual -> operator action
  -> durable accepted history -> closed-window comparison -> analytical use
Rejected/duplicate evidence -> diagnosis and owner-approved correction
```

In a validated RTI design, map these responsibilities to the actual supported
GCC High services. In the shipped offline path, raw landing is `raw.jsonl`,
quality outputs are JSONL, and operational/durable steps are design exercises.
Do not put an unverified service into the diagram as if it has passed preflight.

Reuse Session 04 for notebook engineering and Session 03 for relational
reconciliation. Adding RTI should solve a freshness/action requirement, not
replace a working batch workload merely to show a new capability.

## Decision exercise

Record the operational question, event grain, needed freshness, batch
alternative, selected mode, each boundary's owner, and a condition that would
change the choice. If the only action is tomorrow's reconciliation report,
scheduled batch is a valid starting point.

**Completion check:** The architecture record explains one rejected
alternative and distinguishes tenant-verified components from assumptions.
Keep Shortcuts, Mirroring, and Direct Lake in the separate clinic unless scope
was explicitly changed.
