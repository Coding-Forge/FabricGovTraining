# Optional exercise: AdventureWorks from Azure SQL to Direct Lake

**Purpose:** Walk through a realistic relational source, database mirroring
and a sales semantic model, then discuss what Direct Lake does and does not
replace. **Time:** 45-60 additional minutes after Session 05 or as a separate
follow-up. This is not part of the core 180-minute agenda or its completion
requirements.

**Business question:** Which products and categories account for the ordered
sales amount, and how would an operational change reach a report?

```text
Azure SQL Database: ingot on crucible-forge
  -> Fabric mirrored Azure SQL Database: ingots
  -> replicated Delta tables in OneLake
  -> explicitly created Direct Lake semantic model
  -> Power BI sales report
```

Mirroring replicates data; it does not build a curated star schema. Direct Lake
reads the replicated Delta data, not the original Azure SQL database directly.
Connecting Power BI directly to Azure SQL with Import or DirectQuery is a
different path.

## 1. Preflight and delivery mode: before the walkthrough

The configured training source is database **ingot**, logical server
**crucible-forge**, populated using the Azure SQL AdventureWorks sample option.
For this Azure Government lab, the connection hostname is
`crucible-forge.database.usgovcloudapi.net`. Confirm it against the server's
Overview in the Azure Government portal before connecting; do not substitute
the commercial `.database.windows.net` suffix.

The working Fabric mirrored item is named **ingots**. During setup, the
mirrored item could not be created as `ingot`; the previous Fabric item
named `ingot` was deleted, and the replacement was created as `ingots`.
This records the setup history, not a verified fix for the provisioning
failure. The Azure SQL source database remains **ingot**; do not rename or
delete it.

Use the existing Microsoft Entra service principal **quartermaster** for
the Fabric source connection. Its application (client) ID and client secret
are already available through the approved credential handoff. Also obtain
its Directory (tenant) ID. Enter these values only in the protected connection
dialog; do not paste the secret into SQL, this lab, screenshots or evidence.

Use the Session 05 [readiness gates](../prerequisites.md) and a reviewed
execution card. Record the actual Azure and Fabric clouds, tenant, workspace,
capacity, connection identity, selected tables and approved resource names
in a separate [capability record](../artifacts/capability_matrix.md).
Do not put credentials or completed tenant records in this repository.

Before delivery, the source owner and Fabric administrator verify:

1. Azure SQL mirroring and the chosen Direct Lake experience are available
   in the actual delivery cloud and region. The source and Fabric workspace
   must meet the documented tenant requirements; a commercial source is not
   proof of a supported path into GCC High.
2. The source's tier/purchasing model is eligible. Current documentation
   excludes DTU Free/Basic and Standard below 100 DTUs; check the actual
   configuration rather than assuming the sample or a free offer qualifies.
   Do not resize the database without owner approval.
3. The source is a supported writable primary, with no conflicting CDC,
   Synapse Link or existing mirror in another workspace. Review current
   database, table and column limitations.
4. The SQL logical server has the required primary managed identity, the
   connection principal has the documented minimum mirroring permissions,
   and the approved network route works. Complete the source setup in
   section 3 before class; do not enable broad firewall access or grant
   `db_owner` to rescue the demonstration.
5. The Fabric capacity is running, required tenant settings are approved,
   the creator has the documented workspace role, and an intended report
   viewer is available for the consumer check.
6. Initial replication, model creation and report validation have been
   rehearsed with an agreed stop time and cleanup owner.

The default walkthrough is **read-only against AdventureWorks**. Creating
the mirror still changes replication configuration and requires approval.
Do not change sample rows, source schemas or shared resources during class.
Source permissions, RLS and masking do not automatically become equivalent
controls on the OneLake copy; secure and test the analytical route separately.

If a gate fails, inspect approved prepared evidence or discuss the design.
Record participant executed, presenter demonstrated, prepared evidence
reviewed, design only or blocked. Neither screenshots nor expected SQL
results establish live mirroring or Direct Lake support.

## 2. Inspect AdventureWorks and capture a baseline: 10 minutes

Connect to **ingot** with an approved SQL client. Run this read-only inventory:

```sql
SELECT TABLE_SCHEMA, TABLE_NAME, COLUMN_NAME, DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_SCHEMA = 'SalesLT'
  AND TABLE_NAME IN
      ('Product', 'ProductCategory', 'SalesOrderHeader', 'SalesOrderDetail')
ORDER BY TABLE_NAME, ORDINAL_POSITION;
```

This exercise targets **AdventureWorksLT**, the schema commonly supplied by
the Azure SQL sample option. Confirm it actually exists; full AdventureWorks
uses different schemas and is not a drop-in replacement. If these objects
or required columns are missing, stop and have the technical lead adapt and
rehearse a separate execution card rather than guessing table names.

| Source table | Grain/key | Role |
| --- | --- | --- |
| SalesLT.ProductCategory | One category / ProductCategoryID | Category lookup |
| SalesLT.Product | One product / ProductID | Product attributes |
| SalesLT.SalesOrderHeader | One order / SalesOrderID | Order date and header |
| SalesLT.SalesOrderDetail | One order line / SalesOrderID + SalesOrderDetailID | Quantity and transaction prices |

Select only these four tables, not the entire database. Customer/address
tables and large product images are unnecessary for this exercise.
Review mirrored columns during rehearsal: **computed columns do not mirror**.
In particular, do not depend on `SalesOrderDetail.LineTotal` or
`SalesOrderHeader.TotalDue` being available downstream.

Define **Ordered Sales Amount** as the sum of each line's
`OrderQty * UnitPrice * (1 - UnitPriceDiscount)`, rounded to four decimal
places per line. It excludes tax and freight and is not a claim about
recognized revenue. Transaction `UnitPrice`, not current `Product.ListPrice`,
determines historical sales.

Capture this baseline from the source:

```sql
SELECT
    COUNT_BIG(*) AS OrderLines,
    COUNT(DISTINCT SalesOrderID) AS OrdersWithLines,
    SUM(CAST(OrderQty AS bigint)) AS UnitsOrdered,
    SUM(CAST(OrderQty * UnitPrice * (1 - UnitPriceDiscount)
        AS decimal(19, 4))) AS OrderedSalesAmount
FROM SalesLT.SalesOrderDetail;

SELECT
    p.ProductID,
    p.Name AS ProductName,
    c.Name AS CategoryName,
    COUNT_BIG(*) AS OrderLines,
    SUM(CAST(d.OrderQty * d.UnitPrice * (1 - d.UnitPriceDiscount)
        AS decimal(19, 4))) AS OrderedSalesAmount
FROM SalesLT.SalesOrderDetail AS d
JOIN SalesLT.Product AS p ON p.ProductID = d.ProductID
LEFT JOIN SalesLT.ProductCategory AS c
    ON c.ProductCategoryID = p.ProductCategoryID
GROUP BY p.ProductID, p.Name, c.Name
ORDER BY OrderedSalesAmount DESC, p.ProductID;
```

Record actual values and several product keys in the approved evidence
location. Sample versions can differ, so there are no hard-coded expected
totals. Confirm nonnull measure inputs, unique lookup keys, no detail rows
without a matching product/header, and no nonnull product category keys
without a matching category. A null category can be retained as an explicit
uncategorized group. Do not interpret missing joins as successful validation.

## 3. Create or inspect the Azure SQL mirror: 15 minutes

Complete **3.1 before class** with the source owner and Fabric administrator.
The 15-minute walkthrough covers **3.2-3.3**. These instructions use the
training resources directly; UI labels can vary by tenant.

### 3.1. Prepare crucible-forge and quartermaster

1. In the Azure Government portal, open SQL server **crucible-forge**.
   Under **Security -> Identity**, verify that its **System assigned managed
   identity** is **On** and is the primary identity. If it is not configured,
   the source owner enables it and saves the change before rehearsal.
   Do not replace an existing primary user-assigned identity during class;
   have the owner verify its supported configuration separately.
2. Verify that the server has a Microsoft Entra administrator. In SSMS,
   configure **Tools -> Options -> Azure Services -> Azure Cloud** as
   **AzureUSGovernment**. Also register **Azure US Government** under
   **Tools -> Options -> Environment -> Accounts**, using authority
   `https://login.microsoftonline.us/`. These are separate configurations:
   the Azure Services setting alone does not configure the Accounts sign-in.
3. Connect SSMS to `crucible-forge.database.usgovcloudapi.net` using
   **Microsoft Entra MFA** as the approved Entra administrator. Select the
   Government account, not a retained commercial account. Open a query
   against **master** and verify the server identity:

   ```sql
   SELECT *
   FROM sys.dm_server_managed_identities
   WHERE is_primary = 1;
   ```

   Confirm the expected primary identity. This server identity publishes
   replicated data to OneLake; it is not the `quartermaster` connection
   identity.
4. Open a query connected to database **ingot**, not **master**. This training
   setup uses a contained Entra database user, without requiring a server
   login. Check the database context and principal:

   ```sql
   SELECT DB_NAME() AS CurrentDatabase;

   SELECT name, type_desc
   FROM sys.database_principals
   WHERE name = N'quartermaster';
   ```

   Confirm CurrentDatabase is `ingot`. If the user is absent, create it:

   ```sql
   CREATE USER [quartermaster] FROM EXTERNAL PROVIDER;
   ```

   A user in `master` alone does not grant access to `ingot`. Verify any
   existing user's identity before reuse; do not drop or recreate it. If
   name resolution fails or finds duplicate names, stop for the identity
   administrator to resolve the mapping or directory-read permissions.
   The approved database
   administrator then grants the mirroring connection permissions in **ingot**:

   ```sql
   GRANT SELECT, ALTER ANY EXTERNAL MIRROR,
       VIEW DATABASE PERFORMANCE STATE, VIEW DATABASE SECURITY STATE
   TO [quartermaster];
   ```

   These are the documented connection permissions; do not add `db_owner`.
   They authorize mirroring setup and reading the source, not arbitrary
   writes to AdventureWorks rows.
5. Verify the approved network route to **crucible-forge**. A firewall rule
   that permits your SSMS client IP does not automatically permit Fabric.
   For a gateway route, confirm that the assigned gateway is online and
   can resolve and reach the server through the approved firewall/private
   endpoint. For a direct cloud connection, the network owner must approve
   the required Fabric access. Do not enable **Allow Azure services** or
   widen firewall rules as an unreviewed workaround.
6. In the Government Fabric tenant, the administrator confirms an active
   capacity, a creator with workspace **Member** or **Admin** access, and
   the approved tenant settings **Service principals can call Fabric public
   APIs** and **Users can access data stored in OneLake with apps external
   to Fabric**. The source and workspace must be in the same Entra tenant.
   If OneLake inbound access is restricted, the workspace administrator
   adds the approved Azure resource ID of **crucible-forge** to the workspace's
   Resource Instance Rules. Resolve any other configured network perimeter
   restrictions before the walkthrough.

### 3.2. Create the mirror and source connection

1. In the assigned capacity-backed Fabric workspace, create a **Mirrored
   Azure SQL Database**, or inspect the presenter-owned mirror. Suggested
   training item name: `ingots`; use the assigned name if different.
   Do not provision a second mirror of an already mirrored source.
2. Under **New sources**, select **Azure SQL Database**, then **New connection**,
   or reuse the approved connection after verifying these fields:

   | Connection field | Lab value |
   | --- | --- |
   | Server | `crucible-forge.database.usgovcloudapi.net` |
   | Database | `ingot` |
   | Connection name | `crucible_forge_ingot_quartermaster` (or the assigned existing name) |
   | Data gateway | The rehearsed approved gateway; **None** only for an approved direct route |
   | Authentication kind | **Service principal** |
   | Tenant ID | Directory (tenant) ID for `quartermaster` in the Government tenant |
   | Service principal / Client ID | Existing application (client) ID for `quartermaster`, not its object ID or display name |
   | Service principal key / Client secret | Existing secret **value** from the protected handoff, not the secret ID |

   ![Fabric connection credentials for ingot on crucible-forge using service principal authentication](../../../images/session_05/Mirror_Config.png)

   The screenshot shows the training connection with its secret masked.
   Verify the tenant and client IDs against `quartermaster`'s App registration.
   The **Use Azure Key Vault** button does not establish that reference
   management is available in the tenant; use the approved secret-value
   handoff if no usable Key Vault reference is available.

3. Select **Connect**. Confirm that the connection can list the tables in
   **ingot**. If it fails, preserve the error without credentials and check
   the Government tenant/client ID, secret validity, database permissions and
   approved network route. If **Service principal** authentication is not
   available on the actual tenant path, stop and record the blocked gate
   rather than switching identities without approval.
4. In **Configure mirroring** or **Choose data**, turn off **Mirror all data**
   or clear **Select all**, depending on the UI, and select only:
   **SalesLT.ProductCategory**, **SalesLT.Product**, **SalesLT.SalesOrderHeader**
   and **SalesLT.SalesOrderDetail**. Clear **Automatically mirror future tables**
   if that checkbox is shown.

   ![Fabric Choose data screen showing the default selection of all 13 tables and automatic mirroring of future tables](../../../images/session_05/Choose_Data.png)

   This screenshot shows the **initial defaults**, not the required final
   selection. Change **13 out of 13 tables selected** to the four tables above
   and disable automatic mirroring of future tables before continuing.

5. After the owner approves the configuration, select **Connect** on the
   **Choose data** screen to proceed to **Destination**. Set **Name** to the
   assigned Fabric mirrored-item name, **ingots** for this training setup.

   ![Fabric Destination screen with ingot as the mirrored-item name and a Create mirrored database button](../../../images/session_05/destination.png)

   This earlier screenshot shows the attempted name `ingot`; the replacement
   item was created as **ingots**. Enter `ingots` for this setup rather than
   copying the screenshot's name. This field names the **Fabric mirrored
   database**, not a new Azure SQL database or a Lakehouse, and does not change
   the source database `ingot`.
   Select **Create mirrored database** to finish this wizard. If the UI instead
   offers **Mirror database** without a Destination screen, use that action
   after confirming the assigned item name.

   During creation, Fabric grants the SQL server's primary managed identity
   read/write access to the mirrored item so it can publish to OneLake.
   Do not substitute `quartermaster` for that server identity or remove its
   generated item permissions.

### 3.3. Monitor and reconcile the initial load

1. Open **Monitor replication**. Record each selected table's state,
   initial-load evidence and any errors. Use the rehearsal-derived timeout,
   not a promise of immediate replication.

   ![Fabric mirrored database ingots showing Tables in OneLake, query and semantic model actions, and overall replication status Running](../../../images/session_05/MirroredDB.png)

   The screenshot shows a mirrored item named `ingots` with overall status
   **Running**. It includes more tables than this exercise requires; use the
   assigned item name and validate the four lab tables. Overall Running status
   alone does not prove that every table's initial load has completed or that
   source and target totals agree.

2. Select **Query in T-SQL** on the mirrored item's home page, or open its
   **SQL analytics endpoint** from the experience selector. Inspect the replicated
   tables/columns and run the baseline queries again. First confirm object
   names: older mirrors can encode the source schema into table names.
   Adapt identifiers on the execution card if necessary.
3. Compare source and target aggregates plus the selected product keys and
   values. Compare a stable source snapshot; concurrent changes can make
   two different observation times disagree.

The endpoint queries a read-only analytical copy; it is not the Azure SQL
source connection. A successful initial load does not prove ongoing change
replication, delete handling or recovery. Do not attempt writes through the
endpoint, restart shared replication blindly or treat its preview row limit
as a full table count.

## 4. Build a small Direct Lake sales model: 15-20 minutes

On the rehearsed supported path, open the mirror's SQL analytics endpoint
and select **New semantic model**. Choose the four replicated physical tables,
an assigned workspace and a name such as `ingot_adventureworks_sales`.
Create the model explicitly; do not assume mirroring automatically creates
a default model.

![New semantic model dialog in Gov-Training with Direct Lake on SQL and the four AdventureWorks sales tables selected](../../../images/session_05/Semantic_Model.png)

In this dialog, select **Gov-Training** (or the assigned workspace) and
**Direct Lake on SQL**. Leave **Select all** unchecked and select only
**ProductCategory**, **Product**, **SalesOrderHeader** and **SalesOrderDetail**
from the `SalesLT` schema of **ingots**, as shown. Complete any required model
name field and select **Confirm** when enabled. The screenshot captures table
and storage-mode selection, not a completed model or validated relationships.

This endpoint-based walkthrough targets **Direct Lake on SQL**. Record the
actual connection, table storage modes, behavior settings and supported
query diagnostics. SQL views can trigger DirectQuery fallback on this
experience; the baseline SQL queries are validation tools, not model tables.
If the supported creation path differs, document that path before class.
Do not label an Import or DirectQuery model as Direct Lake.

In **Open data model**, use these one-to-many relationships, all with single
filter direction from the one side:

| One side | Many side |
| --- | --- |
| ProductCategory.ProductCategoryID | Product.ProductCategoryID |
| Product.ProductID | SalesOrderDetail.ProductID |
| SalesOrderHeader.SalesOrderID | SalesOrderDetail.SalesOrderID |

This is a small relational/snowflake demonstration, not a production-ready
star schema. Do not add the category parent self-relationship or bidirectional
filters. Discuss flattening product/category attributes upstream for a
curated model. Keep the numeric types appropriate for prices, discounts and
quantities, and hide technical keys from ordinary report authoring.

Use these measures, replacing table names with the model's actual names:

```dax
Order Lines = COUNTROWS('SalesOrderDetail')

Orders With Lines = DISTINCTCOUNT('SalesOrderDetail'[SalesOrderID])

Units Ordered = SUM('SalesOrderDetail'[OrderQty])

Ordered Sales Amount =
SUMX(
    'SalesOrderDetail',
    ROUND(
        'SalesOrderDetail'[OrderQty]
            * 'SalesOrderDetail'[UnitPrice]
            * (1 - 'SalesOrderDetail'[UnitPriceDiscount]),
        4
    )
)

Average Order Amount =
DIVIDE([Ordered Sales Amount], [Orders With Lines])
```

Create separate measures; the block is not a single pasteable model command.
Format Ordered Sales Amount and Average Order Amount appropriately.
Validate numeric precision against the SQL baseline before interpreting
formatted display values.

Create a report with cards for the baseline measures, a category/product
matrix for Ordered Sales Amount, and an OrderDate slicer. Match the unfiltered
cards and product rows to SQL, then check one product filter and one date
filter with equivalently filtered SQL.

Explain two traps: summing header totals after joining to order lines duplicates
order amounts, and counting header rows under a product filter does not count
orders containing that product with these single-direction relationships.
`Orders With Lines` counts distinct orders in the filtered detail table.
Product-level order counts are not additive across products.

Test the report using the approved intended viewer and record the connection
identity and access route. If no consumer security test is prepared, keep
that gate open rather than treating presenter access as proof.

### Rehearsal finding: report visibility is not refresh success

In the current training rehearsal, the four lab tables showed Running with
completed replication: Product 295 rows, ProductCategory 41, SalesOrderHeader
32 and SalesOrderDetail 542. SQL could query Product, and lineage connected
`ingots` to `ingot_adventureworks_sales`. The report displayed a sales amount
consistent with the source baseline, but semantic-model refresh still failed
with "cannot access the source Delta table" for Product or SalesOrderHeader.
The root cause remains unresolved and Direct Lake execution is **not verified**.
These observations are rehearsal evidence, not universal expected sample counts
or a claim that the problem is fixed.

If this occurs, preserve the new refresh error, request ID and timestamp.
Check the source item binding, per-table replication and effective identity;
SQL query success alone does not establish Direct Lake file access. Do not
remove required tables, widen permissions or restart shared replication without
an identified cause. "Invalid Date" under **Data refreshed** is a missing or
invalid refresh timestamp display, not proof of corrupt source date columns.
Use the working report as explicitly limited evidence while refresh is open;
do not claim a successful end-to-end Direct Lake lab.

## 5. Direct Lake conversation and optional freshness extension: 5-15 minutes

Discuss these questions against the actual diagram and evidence:

| Question | Expected distinction |
| --- | --- |
| Where does a report read data? | Direct Lake loads needed Delta columns into model memory; it does not query Azure SQL directly on this path. |
| Does mirroring remove engineering? | Replication does not define grain, quality, conformed dimensions or business measures. |
| Do we still refresh? | Source commit, replicated table visibility, model framing/update and report requery are separate boundaries. |
| Is Direct Lake always faster? | This small sample verifies correctness, not capacity sizing or production performance. |
| Is SQL fallback universal? | Direct Lake on SQL can fall back subject to conditions/settings; Direct Lake on OneLake does not use that SQL-endpoint fallback. |
| Is source security inherited? | Source controls are not automatically equivalent on the replica; model and underlying data access require separate tests. |

The default exercise leaves AdventureWorks unchanged. For **optional live
change evidence**, prepare a disposable sample copy and a separate reviewed
source-write/reset card before class. Never improvise an update on shared
`ingot`.

One bounded demonstration is an owner-approved rename of one product with
existing order lines. Record its ProductID and exact original name, commit
the approved temporary name, and observe that key/name at the source, replica
and report after the configured model update and a new report query.
Order counts and sales amounts should remain unchanged. Restore the exact
original name through the approved owner and verify restoration at all
three layers. Record observation times with a common clock basis.

If a write/reset rehearsal is unavailable, draw the freshness chain and
label ongoing replication **not tested**. For insert/update/delete accounting,
use the separate synthetic [core mirroring exercise](02_mirroring_lab.md)
with its own approved source objects; do not force its six-order ledger into
AdventureWorks.

## Completion, recovery and reuse

Save the schema/table mapping, source/target baseline comparisons, model
grain and relationships, selected serving-mode evidence, consumer test
result and unresolved gates. A successful report total alone is not proof
of Direct Lake execution or replication health.

On timeout, preserve the error and switch to prepared evidence/design mode.
Only the designated owner cleans up assigned mirrors/models/reports under
the reviewed card. Do not delete `ingot`, stop a shared mirror or remove
identity grants used by another exercise.

This source can later support optional Session 03 SQL/Dataflow ingestion or
Session 04 notebook exploration. Those are separate exercises, not required
setup for this walkthrough. A Lakehouse shortcut to the mirrored Delta
tables is another supported-path discussion, not a shortcut directly to
Azure SQL and not an extra required step here.

## Source-specific references

Recheck these before delivery; general documentation is not Government-cloud
capability evidence:

- [Azure SQL mirroring overview and tier support](https://learn.microsoft.com/en-us/fabric/mirroring/azure-sql-database)
- [Azure SQL mirroring limitations, including computed columns](https://learn.microsoft.com/en-us/fabric/mirroring/azure-sql-database-limitations)
- [Explore a mirrored database](https://learn.microsoft.com/en-us/fabric/mirroring/explore)
- [Create a semantic model](https://learn.microsoft.com/en-us/fabric/data-warehouse/create-semantic-model)
- [Session 05 Direct Lake lesson](../03_direct_lake_semantic_models.md)
