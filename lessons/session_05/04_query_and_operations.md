# Lesson 4: Trace an operational metric to its contract

**Outcome:** Specify one useful visual and distinguish event-time analysis
from arrival-time monitoring. **Exercise:** [Lab 3](labs/03_operations_lab.md).
**Status:** Metric design and local evidence are available; live query/visual
implementation is gated.

## Define the metric before the chart

| Metric | Input and definition | Important caveat |
| --- | --- | --- |
| Latest reading per device | Accepted rows; greatest event time, ID as deterministic tie-break | Last arrival may be an older event |
| Out-of-range readings | Accepted rows; temperature <15 or >30 | Count readings, not distinct devices |
| Mean latency by site | Accepted rows; sum arrival-minus-event seconds / count | Local clock is simulated |
| Late-arrival trend | Accepted rows; latency >120 grouped by arrival window | Not a quality rejection count |
| Volume | Label whether received attempts or unique accepted events | Duplicate retries inflate attempts |

For the baseline, each of three devices has sixteen accepted readings.
Out-of-range counts are 5, 5 and 4 for DEVICE-01, DEVICE-02 and DEVICE-03.
These are **14 readings across three devices**, not fourteen devices.
The latest accepted event IDs end in `000019`, `000039` and `000059`.
See the [answer key](artifacts/expected_results.md) for site latency.

## A useful operational view

Choose a bar chart of out-of-range readings by device or a latest-reading
table with temperature, source time and freshness. State the accepted source,
filters, event window, units, threshold, update expectation and action owner.
Show late and reject indicators separately; a low valid count can indicate
missing data rather than healthy devices.

An unrefreshed view should say when it was last updated. Source-reported `OK`
does not imply that the measurement is inside the teaching operating range.
No alert/action integration is implemented in this build.

For a live path, verify the intended operator can open the visual, execute its
saved query and observe a controlled update in the actual tenant. Record refresh
and identity evidence. For fallback, sketch the view and inspect local values.
A static sketch is not a live dashboard.

**Completion check:** Explain one metric's grain, clock, filter, denominator,
threshold, expected baseline and intended response without naming a product.
