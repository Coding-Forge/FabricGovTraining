# Session 05: Offline baseline answer key

**Scope:** Producer default count 60, seed 5, all six faults enabled; checker
late threshold 120 seconds. Python local execution only.

| Measure | Expected |
| --- | ---: |
| Physical raw lines | 60 |
| Unique accepted events | 48 |
| Rejected attempts | 12 |
| `duplicate_event_id` | 3 |
| `missing_device_id` | 3 |
| `invalid_measurement` | 3 |
| `unsupported_schema` | 3 |
| Late accepted readings | 3 |
| Out-of-order accepted readings | 6 |
| Out-of-range accepted readings | 14 |

`60 = 48 + 12`; `12 = 3 + 3 + 3 + 3`. Duplicates are already rejected.
All three late readings are also out of order. Three further readings are out
of order but not late. There are no live service receipt counts in this key.

Fault evidence uses one-based source lines:

| Example | Source lines | Explanation |
| --- | --- | --- |
| Duplicate | 2, 22, 42 | Exact repeats of 1, 21, 41 |
| Missing device | 3, 23, 43 | Blank key |
| Malformed temperature | 4, 24, 44 | `sensor error` |
| Late and out of order | 5, 25, 45 | Latency 182 seconds |
| Out of order, not late | 6, 26, 46 | Latency 12 seconds |
| Unsupported schema | 7, 27, 47 | Version 2 |

Every other accepted row has simulated latency 2 seconds. Each device has
sixteen accepted rows and total latency 222 seconds (mean 13.875 seconds).

| Device | Site | Accepted | Out-of-range readings | Latest accepted ID |
| --- | --- | ---: | ---: | --- |
| DEVICE-01 | SITE-01 | 16 | 5 | S05-SEED5-000019 |
| DEVICE-02 | SITE-02 | 16 | 5 | S05-SEED5-000039 |
| DEVICE-03 | SITE-01 | 16 | 4 | S05-SEED5-000059 |

SITE-01 has 32 accepted rows and latency sum 444 seconds; SITE-02 has 16 and
222 seconds. Both means are 13.875 seconds; both maximum latencies are 182.
Out-of-range is <15 or >30, not measurement-invalid.

For a twenty-record default run: raw 20, accepted 16, rejected 4, one per
rejection reason, one late and two out of order. With `--faults` empty:
all raw records are accepted, no lateness/order flags, but valid out-of-range
temperatures may still occur.

The [full reconciliation window](../05_durable_reconciliation.md) contains all
48 accepted rows. Starting the same window at midnight excludes source lines
5, 6, 25 and 45: three late events and the first out-of-order-only event.
That window yields 44. These are expected file-scope counts, not evidence
that any live watermark or durable transfer has been exercised.

Counts for custom volume/fault combinations must be derived from the injected
slots; seed changes temperature-dependent metrics. Do not weaken assertions
or apply this answer key to altered source data.
