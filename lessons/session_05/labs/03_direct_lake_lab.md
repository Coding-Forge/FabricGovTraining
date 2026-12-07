# Lab 3: Model, secure and trace freshness

**Time:** 25 minutes.
**Reference:** [Direct Lake deep dive](../03_direct_lake_semantic_models.md).
**Start:** Prepared model scaffold over an independent baseline, or the
[model contract](../artifacts/semantic_model_contract.md) in design mode.

## 0-5: Inspect grain and serving mode

Record the exact Direct Lake experience, model source/connection and evidence
of table storage mode. If evidence is unavailable, mark not tested.
Draw Regions (one) to Orders (many), single-direction filter. Identify unique
keys, matching types and orphan-region checks.
Do not create a relationship from display labels or hide duplicate keys.

## 5-12: Predict and inspect measures

Review [DAX definitions](../artifacts/dax/order_measures.dax).
Predict Order Count, Order Amount and Average Order Amount at total and region
level. Then, on the live card, create/review the measures and a table using
Regions[RegionName] plus those measures. Otherwise calculate from the supplied
CSV rows and label the result an offline expectation.

Baseline expected amounts are total 700, North 420 and South 280.
Explain why filtering North should select three fact rows, not merely change
the label on the grand total.

## 12-17: Test intended-consumer access

Identify report/model permissions, source access requirements and actual
connection identity. On an approved, preflighted RLS demonstration, a North-only
viewer should see baseline three orders totaling 420. Use an actual intended
viewer identity, not a workspace administrator.

In design mode, specify the same permitted result and a safe unauthorized-user
test without executing it. Record role simulation separately from real-user
testing. Do not create/revoke user grants during the exercise.

## 17-22: Trace the correction

The source operator applies the full approved change sequence, or the
facilitator presents the prepared final state. Do not rerun another module's
changes on the same already-modified source.

Verify final curated rows against [orders_final.csv](../artifacts/data/orders_final.csv).
Trace source commit, downstream table visibility, model framing/update and
report requery. Record each actual timestamp/action, or write "not tested"
and explain the intended check.

Expected final report: six orders totaling 730; North three totaling 440;
South three totaling 290. North-only viewer: three totaling 440.
Inspect O102, O106 and O107, not just totals.

## 22-25: Explain and hand off

Complete the model contract and record actual mode, consumer result and one
freshness boundary. Diagnose "curated table 730, report 700" before assuming
replication failed. Explain why SQL DirectQuery fallback must not be assumed
for Direct Lake on OneLake.

**Acceptance:** Correct relationship and measure reasoning, selected mode
supported by evidence or explicitly untested, honest consumer-security state
and a traceable freshness chain. Offline calculations are not DAX execution
or Direct Lake validation.

**Recovery:** Use the prepared model diagram and expected values if any live
gate fails. Do not switch to Import and report Direct Lake success.
