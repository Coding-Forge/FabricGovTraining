# Lab 2: Did the changes replicate?

**Time:** 15 minutes. **Reference:** [Mirroring lesson](../02_mirroring.md).
**Starting state:** Independent database baseline, not the already corrected
shortcut demo. Six orders total 700.

**Minutes 0-3:** Identify the selected mirroring experience, source, target,
source change operator and evidence of initial-load completion. If not live,
mark those fields not tested and use the scenario snapshots.

**Minutes 3-10, live path:** Follow the reviewed execution card. Only the
approved source operator applies O102 update, O107 insert and O106 delete,
in that order and only where supported. Observe each stage within the
rehearsed timeout. Read the actual downstream keys/values and record source
commit and observation times. Do not write to the mirrored analytical target.

**Minutes 3-10, design path:** Predict each stage before opening these
[baseline](../artifacts/data/orders_baseline.csv),
[updated](../artifacts/data/orders_updated.csv),
[inserted](../artifacts/data/orders_inserted.csv) and
[final](../artifacts/data/orders_final.csv) snapshots.
For each transition, list missing, extra and changed keys. Treat them as
expected states, not service captures.

| Stage | Expected rows / amount | Actual rows / amount and key evidence | State |
| --- | --- | --- | --- |
| Baseline | Predict | To record | To record |
| O102 update | Predict | To record | To record |
| O107 insert | Predict | To record | To record |
| O106 delete | Predict | To record | To record |

**Minutes 10-13:** A target reports six rows and total 700 after all changes.
Is it correct? Identify the exact stale/missing/extra keys and first diagnostic
checks. Explain why restarting the whole mirror is not the first safe action.

**Minutes 13-15:** Compare with the [answer key](../artifacts/scenario.md).
Record mode, tested operations, observed lag or not-tested status, recovery
owner and next action in the [capability record](../artifacts/capability_matrix.md).

**Acceptance:** Final key set is O101-O105 plus O107; O102 = 220, O106 absent,
O107 = 60. Six rows total 730. Equal counts alone do not satisfy the check.
Do not claim an operation verified unless its actual tenant behavior was tested.

**Recovery:** At timeout, preserve the current stage and switch to worksheet
mode. Do not reapply inserts or reset a shared mirror blindly.
