# Session 05 architecture decision record

**Blank template:** Copy to an approved evidence location before completing.
Do not store customer-specific details or credentials in the public repository.

| Decision field | Record |
| --- | --- |
| Record ID, author, review date and package snapshot | |
| Agreed session purpose, audience, duration and clinic boundary | |
| Operational question and response owner | |
| Event grain and global/source-scoped identity | |
| Needed freshness, outage tolerance and retention | |
| Batch alternative and why accepted/rejected | |
| Selected design and revisit condition | |
| Synthetic source approval and intended volume | |

## Boundary map

State exact supported services only after validation; otherwise write planned
or not tested. Use local JSONL names for the offline path.

| Boundary | Selected component/path | Intended identity / owner | Verified evidence or open gate |
| --- | --- | --- | --- |
| Production to raw landing | | | |
| Raw to accepted/rejected | | | |
| Accepted to operational query/visual | | | |
| Accepted to durable history | | | |
| Closed-window comparison | | | |
| Monitoring/retry | | | |

## Contract and fallback

| Item | Decision |
| --- | --- |
| Source clock versus real receipt clock | |
| Quality precedence, duplicate scope and conflict handling | |
| Lateness threshold, closure cutoff and revision policy | |
| Per-module live/demo/offline/design state | |
| Fallback and what it does not prove | |
| Network/access/retention boundaries | |
| Scope/tenant blockers with owners and dates | |
| Customer reviewer and sign-off | |

**Acceptance:** A justified alternative, explicit assumptions and evidence,
and a named revisit trigger. A completed diagram is not tenant validation.
