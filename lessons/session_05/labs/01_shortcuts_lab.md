# Lab 1: Reference or copy?

**Time:** 15 minutes. **Reference:** [Shortcuts lesson](../01_shortcuts.md).
**Starting state:** Independent baseline of six orders totaling 700.

## Common worksheet

**Minutes 0-4:** A team already owns the orders dataset. Analysts need current
regional totals without maintaining another ingestion copy. Draw source target
path, shortcut path, connection and reader. Name the source owner and the
intended consumer role, leaving unknown actual values explicitly unconfirmed.
Choose reference or copy and give the requirement that drives the choice.

**Minutes 4-10, live path:** Follow the reviewed execution card to create or
inspect only the assigned shortcut. Record which action you actually performed.
Read the baseline through the intended consumer route. The source owner
changes only O102 from 200 to 220. Inspect the source and shortcut results,
recording values and observation times. Use a typed table consumer only if
the source/table representation has passed preflight.

**Minutes 4-10, design path:** Compare
[baseline](../artifacts/data/orders_baseline.csv) and
[updated snapshot](../artifacts/data/orders_updated.csv).
Identify the changed key and calculate the expected total. Mark access and
freshness as not tested. Explain why these two local files do not prove a
shortcut, and why a CSV shortcut alone is not a Direct Lake-ready table.

**Minutes 10-13:** Diagnose this scenario: the source is reachable by its
owner, but the intended consumer cannot read the shortcut. Identify the
caller/connection/source permission checks before proposing a workaround.
Then explain the consequence if the owner moves the target path.

**Minutes 13-15:** Record the decision, actual mode, observed/expected baseline
and correction, access route, owner and one unresolved question in the
[capability record](../artifacts/capability_matrix.md).

**Acceptance:** Six baseline rows total 700; after the correction, six total
720, with O102 = 220. Explain when independent retention or transformation
would make copy preferable. Actual access/freshness checks are required to
mark the tenant capability verified.

**Recovery:** Preserve the failure and stop at the card's timeout. Continue
with the worksheet; do not broaden permissions or write through the shortcut.
