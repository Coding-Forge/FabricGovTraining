# Lesson 4: Surface notebook-prepared data in Warehouse Gold

**Session 04 | Shared publication walkthrough for both examples**  
**Output:** Physical Warehouse Gold tables populated from verified Lakehouse transfer tables.

**Micro-fixture SQL:** The executable contracts and counts here belong only to
the four-order/nine-event examples. For realistic datasets, follow
[main-lab publication](09_realistic_data_lab.md#9-copy-validate-and-publish-warehouse-gold)
and its separate `s04_lab_` SQL assets. The handoff/safety principles below apply
to both tiers; their table names, schemas, and expected results are not interchangeable.

**Create and attach a Warehouse first.** In your assigned Fabric training
workspace, select **+ New item -> Warehouse**, enter an approved name such as
`TrainingWarehouse`, and select **Create**. Use an existing assigned, isolated
training Warehouse instead if the facilitator has already provided one; do not
recreate it or use a production/shared target. Creation requires the customer's
approved workspace access and capacity.

Import the lesson 04 starter or solution and add that Warehouse using
**+ Data sources -> Warehouses**. In the notebook explorer, set the Warehouse
as **primary**, then run the first read-only cell to check the actual database
name with the facilitator. Fabric notebooks can use **T-SQL**, not just Python:
these cells execute on the connected Warehouse. This is different from Spark
SQL and from the read-only Lakehouse SQL analytics endpoint.

The generated T-SQL notebook has a separate approval stop in each DDL and
publication cell. Read the preceding Markdown and edit that cell's
`@Proceed` from `0` to `1` only after the facilitator confirms the specific
operation. Run cells deliberately rather than using Run all. T-SQL notebook
cells run in separate SQL sessions, so each cell declares its own variables.
If the four lesson 04 tables already exist and their definitions are approved,
skip the creation cell rather than rerunning it.

**Before running publication:** The DDL below creates empty Warehouse tables;
it does not load them. After lesson 02 (and lesson 03 for devices), use the
T-SQL handoff in section 2 to read the Lakehouse transfer tables and insert
their rows into Warehouse `stg`. Verify staging before running publication.
The separate PySpark staging notebook and copy activities are alternatives,
not additional steps; do not combine transfer routes for the same batch.

## What actually moves?

A notebook variable is not visible to Warehouse SQL. A Lakehouse Delta table does not automatically become a Warehouse table because both use OneLake.

The handoff is an explicit transfer of flat, typed records:

```text
Successful notebook + reviewed quality/count/batch evidence
  -> Lakehouse Delta transfer table
  -> Verified copy into Warehouse staging
  -> SQL validation and transactional Gold replacement
  -> Model freshness step and intended-consumer check
```

The Lakehouse SQL analytics endpoint is a query surface, not the place to issue T-SQL inserts into Lakehouse tables. Run the SQL below in the connected training **Warehouse** via T-SQL notebook cells or the Warehouse query editor.

Before this handoff, use [the column-selection walkthrough](07_silver_column_design.md) to explain why accepted Silver retains useful business/context/lineage fields while the transfer contract is narrower. Notebook exploration and Data Wrangler help discover transformations; neither publishes Warehouse Gold.

## 1. Prepare fixed contracts in an isolated Warehouse

Use one dedicated training Warehouse per pair and no concurrent writers. The table names are intentionally prefixed `s04_` to avoid Session 03 objects. Run setup once. If a target already exists with unknown data or an incompatible definition, stop and use a fresh isolated target; do not drop or repair it automatically.

```sql
IF SCHEMA_ID('stg') IS NULL EXEC('CREATE SCHEMA stg');
IF SCHEMA_ID('gold') IS NULL EXEC('CREATE SCHEMA gold');

CREATE TABLE stg.s04_accepted_order_line
(
    batch_id varchar(64) NOT NULL,
    order_id varchar(20) NOT NULL,
    line_number int NOT NULL,
    customer_id varchar(20) NOT NULL,
    customer_name varchar(100) NOT NULL,
    sku varchar(30) NOT NULL,
    quantity int NOT NULL,
    unit_price decimal(18,2) NOT NULL,
    line_amount decimal(18,2) NOT NULL
);

CREATE TABLE gold.s04_accepted_order_line
(
    batch_id varchar(64) NOT NULL,
    order_id varchar(20) NOT NULL,
    line_number int NOT NULL,
    customer_id varchar(20) NOT NULL,
    customer_name varchar(100) NOT NULL,
    sku varchar(30) NOT NULL,
    quantity int NOT NULL,
    unit_price decimal(18,2) NOT NULL,
    line_amount decimal(18,2) NOT NULL,
    published_at_utc datetime2(6) NOT NULL
);

CREATE TABLE stg.s04_device_daily
(
    batch_id varchar(64) NOT NULL,
    reading_date date NOT NULL,
    device_id varchar(20) NOT NULL,
    reading_count bigint NOT NULL,
    min_temperature_c decimal(8,2) NOT NULL,
    max_temperature_c decimal(8,2) NOT NULL,
    avg_temperature_c decimal(8,2) NOT NULL
);

CREATE TABLE gold.s04_device_daily
(
    batch_id varchar(64) NOT NULL,
    reading_date date NOT NULL,
    device_id varchar(20) NOT NULL,
    reading_count bigint NOT NULL,
    min_temperature_c decimal(8,2) NOT NULL,
    max_temperature_c decimal(8,2) NOT NULL,
    avg_temperature_c decimal(8,2) NOT NULL,
    published_at_utc datetime2(6) NOT NULL
);
```

The contracts set explicit lengths, numeric precision, and grain. The supplied fixtures fit these lengths. Real transformations must also validate string lengths, approved currency/units, schema versions, and all required business fields before transfer.

## 2. Handoff: Load Lakehouse tables into Warehouse staging

The Warehouse can read Lakehouse Delta tables through the Lakehouse SQL
analytics endpoint and insert the results into an existing Warehouse table.
The Warehouse remains the **primary** connection and write destination; the
Lakehouse endpoint is the **read source**. This T-SQL path does not use the
Spark-to-Warehouse connector.

Use the Lakehouse in the same workspace as the Warehouse. Add its SQL analytics
endpoint as a notebook data source if needed and find the actual Lakehouse and
schema names in the explorer. In **every** source query and insert cell below,
replace `[YOUR_LAKEHOUSE].[dbo]` with those names; `dbo` is only an example.
Each notebook cell has its own SQL session, so edits or variables in one cell
do not configure another. Source tables must already exist from the earlier
notebooks, and endpoint synchronization and permissions must allow the read.
If a table is missing, inaccessible, or stale, stop and resolve that with the
facilitator rather than inventing rows.

Work in a dedicated Warehouse with no concurrent writers or source overwrites.
The checks and inserts are for a small teaching fixture, not a concurrency-safe
production ingestion framework. Each insert checks its target and source in
the **same cell** as the write and is disabled by default in the notebook.
Do not run both this route and a different transfer route for the same batch.

### Orders: inspect, load, and verify

First inspect the source and destination. The source should contain the three
accepted order lines from lesson 02: 251.00, 30.00, and 15.00, totaling
296.00, all in batch `s04-orders-001`. The staging table must be empty.
These are read-only queries; neither moves data.

```sql
-- notebook: read
SELECT batch_id, order_id, line_number, customer_id, customer_name,
       sku, quantity, unit_price, line_amount
FROM [YOUR_LAKEHOUSE].[dbo].[s04_order_lines_transfer]
ORDER BY order_id, line_number;
```

```sql
-- notebook: read
SELECT * FROM stg.s04_accepted_order_line;
```

Once the facilitator approves the source, target and write, run the next cell.
It refuses a nonempty target, an unexpected fixture count or total, or
duplicate order-line keys. It inserts only the named batch, using explicit
columns rather than relying on column order.

```sql
-- notebook: write
IF EXISTS (SELECT 1 FROM stg.s04_accepted_order_line)
    THROW 51201, 'Order staging is not empty. Stop and inspect it.', 1;

IF (SELECT COUNT(*) FROM [YOUR_LAKEHOUSE].[dbo].[s04_order_lines_transfer]
    WHERE batch_id = 's04-orders-001') <> 3
    THROW 51202, 'Expected three source order lines in the selected batch.', 1;

IF (SELECT COALESCE(SUM(line_amount), 0)
    FROM [YOUR_LAKEHOUSE].[dbo].[s04_order_lines_transfer]
    WHERE batch_id = 's04-orders-001') <> 296.00
    THROW 51203, 'Unexpected source order-line total.', 1;

IF EXISTS
(
    SELECT order_id, line_number
    FROM [YOUR_LAKEHOUSE].[dbo].[s04_order_lines_transfer]
    WHERE batch_id = 's04-orders-001'
    GROUP BY order_id, line_number
    HAVING COUNT(*) > 1
)
    THROW 51204, 'Source order-line keys must be unique.', 1;

INSERT INTO stg.s04_accepted_order_line
    (batch_id, order_id, line_number, customer_id, customer_name,
     sku, quantity, unit_price, line_amount)
SELECT batch_id, order_id, line_number, customer_id, customer_name,
       sku, quantity, unit_price, line_amount
FROM [YOUR_LAKEHOUSE].[dbo].[s04_order_lines_transfer]
WHERE batch_id = 's04-orders-001';
```

Read staging back. Expect **3 rows and 296.00**, then compare all displayed
columns with the source results, not just the total. If execution fails or
times out, the write may already have succeeded: inspect staging first and
do not blindly retry, delete, or run a second transfer.

```sql
-- notebook: read
SELECT COUNT(*) AS staging_rows, COALESCE(SUM(line_amount), 0) AS total_amount
FROM stg.s04_accepted_order_line;
```

Inspect each staged business row in a separate result:

```sql
-- notebook: read
SELECT batch_id, order_id, line_number, customer_id, customer_name,
       sku, quantity, unit_price, line_amount
FROM stg.s04_accepted_order_line
ORDER BY order_id, line_number;
```

### Devices: inspect, load, and verify

After lesson 03 succeeds, inspect the source and destination. Expect two
source rows in batch `s04-devices-001`: D01 and D02 on 2026-10-28, with two
accepted readings each. The staging table must be empty.

```sql
-- notebook: read
SELECT batch_id, reading_date, device_id, reading_count,
       min_temperature_c, max_temperature_c, avg_temperature_c
FROM [YOUR_LAKEHOUSE].[dbo].[s04_device_daily_transfer]
ORDER BY reading_date, device_id;
```

```sql
-- notebook: read
SELECT * FROM stg.s04_device_daily;
```

After approval, this cell checks the empty target, source batch count, reading
total and device/day keys before inserting the explicit seven-column contract.

```sql
-- notebook: write
IF EXISTS (SELECT 1 FROM stg.s04_device_daily)
    THROW 51301, 'Device staging is not empty. Stop and inspect it.', 1;

IF (SELECT COUNT(*) FROM [YOUR_LAKEHOUSE].[dbo].[s04_device_daily_transfer]
    WHERE batch_id = 's04-devices-001') <> 2
    THROW 51302, 'Expected two source device/day rows in the selected batch.', 1;

IF (SELECT COALESCE(SUM(reading_count), 0)
    FROM [YOUR_LAKEHOUSE].[dbo].[s04_device_daily_transfer]
    WHERE batch_id = 's04-devices-001') <> 4
    THROW 51303, 'Expected four source device readings.', 1;

IF EXISTS
(
    SELECT device_id, reading_date
    FROM [YOUR_LAKEHOUSE].[dbo].[s04_device_daily_transfer]
    WHERE batch_id = 's04-devices-001'
    GROUP BY device_id, reading_date
    HAVING COUNT(*) > 1
)
    THROW 51304, 'Source device/day keys must be unique.', 1;

INSERT INTO stg.s04_device_daily
    (batch_id, reading_date, device_id, reading_count,
     min_temperature_c, max_temperature_c, avg_temperature_c)
SELECT batch_id, reading_date, device_id, reading_count,
       min_temperature_c, max_temperature_c, avg_temperature_c
FROM [YOUR_LAKEHOUSE].[dbo].[s04_device_daily_transfer]
WHERE batch_id = 's04-devices-001';
```

Read staging back: expect **2 rows and 4 readings**. Compare all columns with
the source results. If the write fails or times out, inspect staging before
any retry; a reported failure does not establish that no rows were written.

```sql
-- notebook: read
SELECT COUNT(*) AS staging_rows, COALESCE(SUM(reading_count), 0) AS total_readings
FROM stg.s04_device_daily;
```

Inspect the staged device/day rows separately:

```sql
-- notebook: read
SELECT batch_id, reading_date, device_id, reading_count,
       min_temperature_c, max_temperature_c, avg_temperature_c
FROM stg.s04_device_daily
ORDER BY reading_date, device_id;
```

Proceed to each publication section only after that example's staging results
match. The orders and devices examples can be completed independently: skip
the devices cells and device publication if lesson 03 has not been run.

### Alternative: PySpark staging notebook

The separate [staging notebook](notebooks/notebook_warehouse_staging.ipynb)
and its [instructions](notebook_warehouse_staging.md) demonstrate the
Spark-to-Warehouse connector instead. That route requires Fabric Runtime 2.0,
supported interactive access, and working connector networking. Its append
cell must not be blindly retried, even if its read-back fails.

### Alternative: Copy activities

Configure two copy activities if demonstrating both examples:

| Setting | Orders | Devices |
| --- | --- | --- |
| Source item | Approved training Lakehouse | Approved training Lakehouse |
| Root | Tables | Tables |
| Actual source table | `s04_order_lines_transfer` | `s04_device_daily_transfer` |
| Warehouse destination | `stg.s04_accepted_order_line` | `stg.s04_device_daily` |
| Table option | Use existing | Use existing |
| Write behavior | Insert | Insert |
| Mapping | Explicitly map the nine transfer columns | Explicitly map the seven transfer columns |
| Expected copied rows | 3 | 2, accounting for 4 accepted events |

Select the actual schema-qualified Lakehouse table shown in the tenant if schemas are enabled. Do not copy nested Silver columns or raw JSON into the flat Warehouse contract.

Warehouse copy may need compatible temporary staging. Verify the supported staging option, storage/network access, and connection identity in the actual tenant. Workspace staging or an approved external staging connection are documented options, not a guarantee of Government availability. Do not invent a direct `COPY INTO` over an arbitrary OneLake URL.

For repeatable fixture loading, use the appropriate reviewed **pre-copy script** for that activity:

```sql
DELETE FROM stg.s04_accepted_order_line
WHERE batch_id = 's04-orders-001';
```

```sql
DELETE FROM stg.s04_device_daily
WHERE batch_id = 's04-devices-001';
```

These scripts touch only the named staging batch. Never configure a pre-copy DELETE/TRUNCATE against the live Gold table. A failed transfer can leave staging empty or partial while the previous Gold stays intact.

Serialize the notebook, copy, validation, and publication for each example. Disable automatic racing retries and do not start a second notebook overwrite while copy is reading its transfer table. Notebook completion alone does not provide a durable cross-service batch manifest.

**Before publication:** Require notebook success, immutable input/batch evidence, reviewed quarantine acceptance, expected transfer counts, successful copy, and a matching staging batch. The fixture checks below are additional guards, not replacements for those controls.

If the transfer path is blocked, stop here and label Warehouse publication unverified. A manually typed result or SQL-only seed would not prove the notebook-to-Warehouse handoff.

## 3. Publish accepted order lines

Run this in its own T-SQL notebook cell or as a separate Warehouse query after the orders copy succeeds. It replaces the entire current teaching Gold snapshot, not an incremental subset of a production fact table.

```sql
DECLARE @BatchId varchar(64) = 's04-orders-001';

BEGIN TRY
    BEGIN TRANSACTION;

    IF (SELECT COUNT(*) FROM stg.s04_accepted_order_line
        WHERE batch_id = @BatchId) <> 3
        THROW 51001, 'Expected three staged accepted order lines.', 1;

    IF EXISTS
    (
        SELECT order_id, line_number
        FROM stg.s04_accepted_order_line
        WHERE batch_id = @BatchId
        GROUP BY order_id, line_number
        HAVING COUNT(*) > 1
    )
        THROW 51002, 'Staged order-line keys must be unique.', 1;

    IF EXISTS
    (
        SELECT 1 FROM stg.s04_accepted_order_line
        WHERE batch_id = @BatchId
          AND (TRIM(order_id) = '' OR TRIM(customer_id) = ''
               OR TRIM(customer_name) = '' OR TRIM(sku) = ''
               OR line_number <= 0 OR quantity <= 0 OR unit_price < 0
               OR line_amount <> CAST(quantity * unit_price AS decimal(18,2)))
    )
        THROW 51003, 'Staged accepted-line contract failed.', 1;

    IF (SELECT SUM(line_amount) FROM stg.s04_accepted_order_line
        WHERE batch_id = @BatchId) <> 296.00
        THROW 51004, 'Unexpected fixture accepted-line total.', 1;

    DELETE FROM gold.s04_accepted_order_line;

    INSERT INTO gold.s04_accepted_order_line
    (
        batch_id, order_id, line_number, customer_id, customer_name,
        sku, quantity, unit_price, line_amount, published_at_utc
    )
    SELECT
        batch_id, order_id, line_number, customer_id, customer_name,
        sku, quantity, unit_price, line_amount, SYSUTCDATETIME()
    FROM stg.s04_accepted_order_line
    WHERE batch_id = @BatchId;

    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    THROW;
END CATCH;

SELECT order_id, line_number, sku, quantity, unit_price, line_amount
FROM gold.s04_accepted_order_line
ORDER BY order_id, line_number;
```

Compare all three business rows with [the orders example](02_nested_json_orders.md#expected-outcome), not just the total. Label 296.00 as an accepted-line amount. Rejected orders/lines remain in Lakehouse quarantine for investigation.

## 4. Publish device/day summaries

Run separately after the devices copy succeeds.

```sql
DECLARE @BatchId varchar(64) = 's04-devices-001';

BEGIN TRY
    BEGIN TRANSACTION;

    IF (SELECT COUNT(*) FROM stg.s04_device_daily
        WHERE batch_id = @BatchId) <> 2
        THROW 51101, 'Expected two staged device/day rows.', 1;

    IF EXISTS
    (
        SELECT device_id, reading_date
        FROM stg.s04_device_daily
        WHERE batch_id = @BatchId
        GROUP BY device_id, reading_date
        HAVING COUNT(*) > 1
    )
        THROW 51102, 'Staged device/day keys must be unique.', 1;

    IF EXISTS
    (
        SELECT 1 FROM stg.s04_device_daily
        WHERE batch_id = @BatchId
          AND (TRIM(device_id) = '' OR reading_count <= 0
               OR reading_date <> CAST('2026-10-28' AS date)
               OR min_temperature_c < -40 OR max_temperature_c > 85
               OR min_temperature_c > max_temperature_c
               OR avg_temperature_c < min_temperature_c
               OR avg_temperature_c > max_temperature_c)
    )
        THROW 51103, 'Staged device summary contract failed.', 1;

    IF (SELECT SUM(reading_count) FROM stg.s04_device_daily
        WHERE batch_id = @BatchId) <> 4
        THROW 51104, 'Expected four accepted device events.', 1;

    DELETE FROM gold.s04_device_daily;

    INSERT INTO gold.s04_device_daily
    (
        batch_id, reading_date, device_id, reading_count,
        min_temperature_c, max_temperature_c, avg_temperature_c,
        published_at_utc
    )
    SELECT
        batch_id, reading_date, device_id, reading_count,
        min_temperature_c, max_temperature_c, avg_temperature_c,
        SYSUTCDATETIME()
    FROM stg.s04_device_daily
    WHERE batch_id = @BatchId;

    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    THROW;
END CATCH;

SELECT reading_date, device_id, reading_count,
       min_temperature_c, max_temperature_c, avg_temperature_c
FROM gold.s04_device_daily
ORDER BY reading_date, device_id;
```

Verify D01 has two accepted readings and 20.00/24.00/22.00 minimum/maximum/average; D02 has two and 30.00/32.00/31.00. These fixture-specific guards are intentionally not a generic production load framework.

The two Gold publications are independent transactions. This walkthrough does not provide atomic publication across both examples.

## 5. Optional handoff: Spark connector writes to Warehouse staging

Microsoft documents `DataFrame.write.synapsesql` for Warehouse writes. The documentation reviewed for this lesson specifies Runtime 2.0 and **interactive Entra user authentication only**, with service principal authentication unsupported. Do not turn a successful interactive demonstration into a claim that the intended scheduled identity is supported.

Use this route only after checking the actual runtime, tenant/cloud availability, Warehouse permissions, network/staging requirements, and execution identity. No `pip install`, hard-coded token, or ad hoc JDBC credential is required by the documented integrated connector.

After clearing only the intended staging batch with the reviewed SQL above, an orders example is:

```python
import com.microsoft.spark.fabric
from com.microsoft.spark.fabric.Constants import Constants

transfer = spark.table("s04_order_lines_transfer")
transfer.write.mode("append").synapsesql(
    "TrainingWarehouse.stg.s04_accepted_order_line"
)
```

Replace `TrainingWarehouse` with the actual approved Warehouse name. This is a write to **Warehouse staging**, not to the Lakehouse SQL analytics endpoint and not directly to Gold.

Append is safe here only with the explicit staging cleanup, isolated target, one writer, completed batch evidence, and subsequent SQL validation. A blind retry can duplicate staging rows and must not be described as idempotent. Verify type mapping against the existing table.

Use only one transfer route for a given batch. The SQL publication and consumer checks remain the same.

## 6. Prove the consumer and the failure boundary

Create/inspect a shared semantic model over the physical Gold tables using a verified mode. For orders, report accepted-line count and accepted-line amount. For devices, report accepted-reading count and the published device/day metrics.

Do not average daily averages across days/devices without an approved weighting rule. Where the intended measure is an average over accepted events, retain/derive an appropriate sum and count rather than treating every daily average as equally weighted.

Verify the mode-specific model freshness behavior, the Gold batch/publication metadata, known values, and the intended reader's access. SQL/OneLake permissions and semantic-model rules are separate boundaries.

With staging unchanged, demonstrate a rerun of the publication cell and confirm identical business rows, allowing publication timestamps to change. Do not rerun the staging insert against a nonempty target. Discuss a failed-copy or missing-batch scenario: do not run publication, preserve the last valid Gold, and record the incomplete current run. If testing an actual rejection, use only a reviewed isolated fixture/staging change and restore it afterward; do not disrupt a shared connection.

## Sources and Government verification

These are product references reviewed on October 28, 2026, not proof of GCC High availability:

- [Load Lakehouse data with a notebook](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-notebook-load-data)
- [Lakehouse copy activity configuration](https://learn.microsoft.com/en-us/fabric/data-factory/connector-lakehouse-copy-activity)
- [Warehouse copy activity configuration](https://learn.microsoft.com/en-us/fabric/data-factory/connector-data-warehouse-copy-activity)
- [Load Lakehouse data into Warehouse using T-SQL](https://learn.microsoft.com/en-us/fabric/data-warehouse/ingest-delta-lake-tsql)
- [Spark connector for Fabric Data Warehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/spark-data-warehouse-connector)
- [Create a Warehouse](https://learn.microsoft.com/en-us/fabric/data-warehouse/create-warehouse)
- [Author and run T-SQL notebooks](https://learn.microsoft.com/en-us/fabric/data-engineering/author-tsql-notebook)

Use paths/endpoints copied from the target environment, not hard-coded commercial-cloud hostnames. Successful execution in one workspace does not establish availability, permissions, or behavior in another; rehearse each selected route in the target environment.
