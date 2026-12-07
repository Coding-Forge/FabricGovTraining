# Lesson 3: Direct Lake semantic-model deep dive

**Outcome:** Explain serving behavior and trace measures, access and freshness
from business rows to an intended consumer.
**Allocation:** 70 minutes, including 25 minutes of Lab 3.

## 1. Separate storage, model and report

Draw `curated Delta tables -> semantic model -> report -> consumer`.
The source supplies typed business rows. The model supplies relationships,
measures and its security rules. The report supplies presentation and filter
context; opening a report does not prove which serving path executed.

Direct Lake uses the VertiPaq engine and loads needed column data from Delta
tables into memory. It is not "no memory" and does not remove capacity limits.
Prepare data upstream rather than treating Direct Lake as an ingestion or
arbitrary-file transformation engine.

| Mode | Query/refresh model | Decision question |
| --- | --- | --- |
| Import | Copies data into the model on refresh; queries model memory | Is a managed import refresh acceptable and useful? |
| DirectQuery | Translates queries to the underlying source | Can the source meet interactive query and security requirements? |
| Direct Lake | Loads needed Delta column data; framing updates metadata references | Are curated compatible tables, capacity and the exact supported experience available? |

Avoid universal performance claims. Data layout, cardinality, relationships,
DAX, concurrency and capacity affect performance. This small exercise tests
correctness and understanding, not production sizing.

## 2. Name the Direct Lake experience

| Experience | Important distinction |
| --- | --- |
| Direct Lake on OneLake | Reads compatible OneLake Delta sources; does not use SQL-endpoint DirectQuery fallback |
| Direct Lake on SQL | Uses a supported source's SQL analytics endpoint for discovery/permission checks; eligible conditions can cause DirectQuery fallback, subject to model behavior settings |

SQL views and SQL granular security can change the SQL experience's query
path. Do not generalize its fallback rules to OneLake. Record the selected
experience, connection, table storage modes, behavior settings and observed
diagnostics where supported. A report returning the expected total alone
does not prove Direct Lake execution.

Supported creation tools and features vary. Demonstrate only what the actual
Government tenant supports. If mode cannot be established, leave that gate
open; an Import demonstration is an alternative, not Direct Lake success.

## 3. Model grain and relationships

Use the [model contract](artifacts/semantic_model_contract.md).
Orders contains one current row per OrderId. Regions contains one row per
RegionCode. Relate Regions (one) to Orders (many) with a single filter
direction from Regions. Reject duplicate dimension keys and orphan regions
before interpreting report totals.

Hide technical keys from ordinary report authoring where appropriate.
Set Amount to a suitable fixed-decimal/currency type and measures to an
appropriate display format. These fixtures use whole monetary units to keep
the arithmetic inspectable.

Use the supplied [DAX](artifacts/dax/order_measures.dax):
Order Count counts rows at the agreed grain, Order Amount sums Amount,
and Average Order Amount divides the two using DIVIDE. Measures evaluate
under filter context; they are not stored totals to sum again.

Baseline checks: total 700 across six orders; North 420 across three; South
280 across three. If both region rows show 700, inspect relationship and
field selection before changing DAX.

## 4. Freshness is a chain, not a slogan

A Direct Lake refresh/framing operation updates metadata references to table
versions; it is not the same full-data-copy operation as Import refresh.
Automatic updates and explicit reframing depend on the selected configuration.
Do not teach "never refresh" or guarantee instantaneous report visibility.

Trace these boundaries independently:

1. The source change commits.
2. The reference/replication and curated table expose the changed business rows.
3. The model frames the intended table version by the configured mechanism.
4. The report issues a new query and displays that result.

For the full scenario, source and curated-table final totals are 730.
Verify O102 = 220, O107 present and O106 absent before blaming the model.
Record source, table, model and report observation times, including any
explicit update/requery action. A visual refresh cannot repair stale source
data, and a framed model does not itself redraw every already-open visual.

## 5. Security: test the intended consumer

Separate source/OneLake permissions, connection identity, semantic-model
permissions and report distribution. Identify whether the rehearsed route
uses SSO or a fixed identity; do not assume permissions propagate identically
across different experiences.

Semantic-model RLS and source-level security are separate controls. For an
approved North-only model-role demonstration, test an intended viewer identity
with the expected final result of three orders totaling 440. Power BI
workspace Admin, Member and Contributor roles are not suitable identities
for proving consumer RLS enforcement.

Role simulation can illustrate filter logic; it does not replace actual
consumer access testing. Test an approved unauthorized identity only where
the customer permits it. Record source-direct-access paths separately:
securing a report is not proof that all underlying data routes are secured.

## 6. Diagnose and explain

| Symptom | Evidence to inspect first |
| --- | --- |
| Source total 730, curated table 700 | Upstream visibility, replication or curation |
| Curated table 730, report 700 | Model table mapping/version, update settings, report query and filters |
| Every region shows grand total | Relationship, key types and chosen report fields |
| Presenter succeeds, viewer fails | Consumer permissions, connection identity and applicable source access |
| SQL experience uses DirectQuery | Observed diagnostics, SQL objects/security, behavior settings and limits |

Use [Lab 3](labs/03_direct_lake_lab.md) to explain one measure, one selected
mode, one access test and one freshness chain. Capture unanswered questions
for the protected Q&A rather than improvising broad permission changes.

References: [Direct Lake overview](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview),
[how Direct Lake works](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-how-it-works),
and [Power BI RLS](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security).
General documentation guides preflight; it does not establish tenant support.
