# Lesson 6: Operate the path and capture Government findings

**Outcome:** Turn an ambiguous failed/delayed path into a bounded owned action.
**Evidence:** [Runbook](artifacts/runbook.md) and
[GCC High finding](artifacts/gcc_high_findings.md).

Monitor distinct stages: producer completion, actual receipt, quality
classification, operational freshness, durable handoff and reconciliation.
Successful production does not prove downstream receipt. Successful receipt
does not prove that rejects or duplicates were handled correctly.

| Symptom | First evidence to inspect | Safe next action |
| --- | --- | --- |
| Produced count exceeds received count | Finite scope, send result, transport diagnostics | Owner-approved retry/reconciliation, not blind resending |
| Reject rate rises | Primary reasons and preserved synthetic payloads | Investigate source/schema; do not loosen rules during class |
| Latest arrival contains old event time | Event/receipt clocks and late flags | Check lateness policy, not merely arrival order |
| Visual is stale | Last update and saved-query result | Label staleness and investigate refresh boundary |
| Durable counts agree but IDs differ | Bidirectional key comparison | Preserve unmatched records and hold closure |
| Permission or capability is blocked | Intended identity, target cloud, exact reproducible step | Record finding and use the named fallback |

Local runs are file-scoped. Replaying the same raw file into a fresh local
quality folder reproduces the answer; it does not prove persistent
exactly-once processing. A future service path needs checkpoint/retry and
cross-run duplicate tests before that claim can be made.

## Findings discipline

Separate observed behavior from suspected cause. Record cloud/tenant context,
UTC observation time, item/connector/version if visible, intended identity
role, expected versus actual behavior, bounded reproduction, approved evidence,
impact, workaround, owner and next review date.

Use states: **verified**, **blocked**, **not tested**, **not in scope**.
Do not label "not tested" as "unsupported." One failed identity test does not
establish that a product feature is absent.

Shortcuts, Mirroring and Direct Lake findings remain separate from the RTI
lab. A workaround is an interim operational choice, not closure of the product
finding. Never paste credentials, customer payloads or unrestricted diagnostic
exports into the public training repository.

**Completion check:** One failed/delayed-path runbook entry and one finding
with a named owner, bounded next test, review date and honest evidence state.
