# Lesson 7: Exit review and evidence handoff

**Outcome:** Leave with reproducible evidence and owned gaps, not a claim that
all planned RTI capabilities worked.

Use these states for each output: **participant executed**, **presenter
demonstrated**, **prepared evidence reviewed**, **design only**, **blocked**.
Add environment: local Python, validated tenant service, or neither.

| Output | Acceptance question | State / evidence / owner |
| --- | --- | --- |
| Architecture | Why real time rather than batch, and what is verified? | To complete |
| Contract/producer | Are seed, count, switches and timestamp meaning recorded? | To complete |
| Quality | Does raw = accepted + rejected, and are reasons and IDs explained? | To complete |
| Operational metric | Is grain, clock, threshold, freshness and action traceable? | To complete |
| Durable comparison | Are scope, key/value differences and late revisions explicit? | To complete |
| Operations/findings | Is the next test or response owned and dated? | To complete |

Ask each pair to explain one rejected record and one late-but-accepted record.
Confirm that duplicates are already in rejects and late flags may overlap.
Ask why a midnight-only window would not have 48 accepted readings.

Local tests establish only the offline foundation. If live ingestion, KQL,
visualization or durable handoff was not executed, retain its gate as open.
Do not call this a production readiness or capacity assessment.

Save completed records and synthetic execution evidence in the approved
customer location. Share the package snapshot and repeat commands so continuity
does not depend on recordings. Assign dates to open GCC High and scope findings;
keep the carry-over clinic as a separate agreed follow-up.
