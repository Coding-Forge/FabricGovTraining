# Semantic-model contract and evidence worksheet

Copy into the approved evidence location. Blank values are not sign-off.

| Field | Training design / actual evidence |
| --- | --- |
| Model/source/report identifiers | To record without secrets |
| Delivery mode | To select |
| Actual Direct Lake experience and connection identity route | Not tested |
| Storage-mode and query-path evidence | Not tested |
| Capacity/limits reviewed and selected behavior settings | Not tested |
| Orders grain | One current row per OrderId |
| Regions grain | One row per RegionCode |
| Key/type/uniqueness/orphan checks | To record |
| Relationship | Regions[RegionCode] 1 -> * Orders[RegionCode], single direction |
| Amount type/format | Fixed decimal, appropriate currency/amount display |
| Measures | Order Count, Order Amount, Average Order Amount |
| Baseline report evidence | Expected 6 / 700; actual to record |
| Final report evidence | Expected 6 / 730; actual to record |
| North baseline/final | Expected 3 / 420 then 3 / 440; actual to record |
| Consumer roles and report/model/source permissions | To record |
| Approved RLS role/test-user result | Not tested; North-only expected as above |
| Approved denied-access case | Not tested, or record not in scope and reason |
| Automatic update / explicit framing mechanism | Not tested |
| Source -> curated table -> model -> report timeline | To record actual observations/actions |
| Remaining gate, owner, next test and due date | To assign |

See [scenario and answer key](scenario.md) and
[measure definitions](dax/order_measures.dax).
Keep security-role simulation separate from actual viewer tests.
Mark offline calculations design only, not executed DAX or tenant validation.
