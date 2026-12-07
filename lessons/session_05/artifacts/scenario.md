# Synthetic order scenario and answer key

**Contract version:** 1. All data is fictional. Monetary amounts are whole
units of a single unspecified currency; there are no exchange-rate effects.
This intentionally small fixture keeps source changes and measure filters
inspectable. It does not represent a production performance workload.

## Files and types

| File | Meaning |
| --- | --- |
| [regions.csv](data/regions.csv) | Stable region dimension: N/North and S/South |
| [orders_baseline.csv](data/orders_baseline.csv) | Initial six current orders |
| [orders_updated.csv](data/orders_updated.csv) | Baseline with O102 amount corrected |
| [orders_inserted.csv](data/orders_inserted.csv) | Updated state plus O107 |
| [orders_final.csv](data/orders_final.csv) | Inserted state minus O106 |

Orders: OrderId nonblank unique text; RegionCode nonblank text referencing
Regions; Amount nonnull fixed decimal. Regions: RegionCode unique text,
RegionName text. One row represents the current state of one order, not an
order line or a change event. No measures sum multiple versions of an order.

These are complete snapshots, not append batches or executable change logs.
Never append all snapshots into one analytical table. The technical lead
stages supported typed tables for the selected tenant experience; CSVs are
not Delta tables. Preserve repository fixtures unchanged.

## Source change plan

Each module starts from an independent baseline or explicitly records reuse.
Only the designated source owner changes the approved isolated source.
Use source-specific execution cards; this package contains no generic
provisioning or source-write scripts.

| Stage | Exact source operation | Expected keys | Count | Total |
| --- | --- | --- | ---: | ---: |
| Baseline | Stage baseline once | O101, O102, O103, O104, O105, O106 | 6 | 700 |
| Updated | Set O102 Amount from 200 to 220 | Same six | 6 | 720 |
| Inserted | Add O107, RegionCode S, Amount 60 | Baseline plus O107 | 7 | 780 |
| Final | Delete O106, previously S/50 | O101, O102, O103, O104, O105, O107 | 6 | 730 |

Shortcuts practice uses only baseline -> updated.
Mirroring and model practice use the full sequence. Do not apply a change
twice, especially the insert. At each stage compare complete keys and values;
equal counts and even equal totals can hide different rows.

## Measure expectations

| State / filter | Orders | Amount | Average amount |
| --- | ---: | ---: | ---: |
| Baseline / all | 6 | 700 | 116.6667 |
| Baseline / North | 3 | 420 | 140.0000 |
| Baseline / South | 3 | 280 | 93.3333 |
| Updated / all | 6 | 720 | 120.0000 |
| Inserted / all | 7 | 780 | 111.4286 |
| Final / all | 6 | 730 | 121.6667 |
| Final / North | 3 | 440 | 146.6667 |
| Final / South | 3 | 290 | 96.6667 |

Averages are shown rounded to four decimal places; DAX should divide the
unrounded amount by count. North-only intended-viewer RLS expectations use
the same North rows, not a manually filtered screenshot.

## Recovery and evidence

Before live execution, the source owner approves a baseline reset on only the
assigned synthetic objects, with expected keys, connection owner, timeout and
cleanup plan. There is no universal safe reset script. If reset is not
rehearsed, stop writes and use snapshots.

Record source commit, source/target read, model update and report requery
times with a common clock basis. Capture expected/actual changed keys, not
secrets or unrestricted tenant exports. Offline snapshot comparison verifies
the exercise contract, not shortcut, replication, security or Direct Lake.
