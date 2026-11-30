# Lab 3: Specify a traceable operational view

**Timebox:** 15 minutes of practice inside the 30-minute query/visual module.
**Default mode:** Design only with local evidence.
**Reference:** [Operational metrics](../04_query_and_operations.md).

## 1. Choose one metric

Select out-of-range readings by device, latest accepted reading per device, or
mean latency by site. Fill in:

| Contract item | Your answer |
| --- | --- |
| Operator question and action owner | |
| Accepted source and input/run scope | |
| Event/arrival window and timezone | |
| Grain, grouping and denominator | |
| Threshold and units | |
| Handling of rejects, duplicates and late rows | |
| Freshness expectation and visible last-update time | |
| Baseline value and evidence | |

Inspect the accepted file and [answer key](../artifacts/expected_results.md).
For out-of-range counts, show 5/5/4 and label fourteen readings across three
devices. For mean latency, explain why both sites have 13.875 seconds even
though their accepted counts are 32 and 16.

## 2. Sketch the view

Draw a bar chart or latest-reading table on the approved worksheet/tool.
Include a staleness indicator and separate quality/late indicators.
Explain the response if valid volume falls to zero; do not interpret missing
data as a healthy fleet.

Discuss why "latest arrival" can select an older source reading and why
source-reported `OK` is not the derived temperature threshold.

## Optional validated tenant branch

Use only an already-built, tenant-verified query/visual with the same contract.
Open it as the intended operator, record expected baseline and an observed
controlled update, then save approved refresh/access evidence.
No saved query or visual is supplied here. A sketch or prepared screenshot
must remain **design only** or **prepared evidence reviewed**, not live built.

**Pass:** One metric is reproducible from its grain, clock and filters, the
visual is labeled with freshness and action, and evidence mode is accurate.
