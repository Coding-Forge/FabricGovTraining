# Transfer Lakehouse results to Warehouse staging

**Session 04 | Run between lessons 02/03 and lesson 04 publication**

This notebook copies the **micro-fixture** results from Lakehouse Delta tables
into existing Warehouse staging tables. It does not create the Warehouse
tables or publish Gold. Lesson 04's DDL creates empty staging/Gold tables;
lesson 04's publication SQL runs only after this notebook verifies staging.

| Selection | Lakehouse source | Warehouse destination | Expected rows |
| --- | --- | --- | --- |
| Orders | `s04_order_lines_transfer` | `stg.s04_accepted_order_line` | 3 |
| Devices | `s04_device_daily_transfer` | `stg.s04_device_daily` | 2 |

These are **not** the `s04_lab_` realistic main-lab contracts. Do not mix the
two tracks. Orders total 296.00 in accepted-line amount; the two device/day
rows account for four accepted readings.

## Before running

1. Run [lesson 02](02_nested_json_orders.md) for orders and, if loading devices,
   [lesson 03](03_device_telemetry.md). Both write to the assigned isolated
   training Lakehouse. Verify the notebook succeeded and review quarantine.
2. Create or use the assigned isolated training Warehouse, attach it as primary
   in the [lesson 04 T-SQL notebook](notebooks/04_warehouse_gold_starter_t-sql.ipynb),
   and run its DDL cell once to create the staging and Gold tables. The
   Warehouse SQL query editor is an alternative. DDL creates no rows. If objects
   already exist with unknown or incompatible data, stop; do not rerun or
   drop them.
3. Use a dedicated Warehouse with **no concurrent writers**. Confirm its exact
   name and that it is in the workspace of the attached default Lakehouse.
   The connector resolves the Warehouse in that workspace by default.
4. The connector must be available in the actual tenant: Microsoft documents
   Warehouse writes for **Fabric Runtime 2.0** and interactive Microsoft Entra
   user authentication, not service-principal authentication. Verify access
   to read/write the named Warehouse staging tables and any required staging,
   network, and cloud support. Do not install packages or paste credentials.
5. Confirm the selected staging tables are empty and their definitions match
   lesson 04. This notebook checks emptiness by reading each existing table; a
   missing table or denied read is a blocker, not permission to create a table.

Orders are selected by default so they can be transferred immediately after
lesson 02. Set `LOAD_DEVICES = True` only after lesson 03 succeeds. To transfer
devices later, set `LOAD_ORDERS = False` and `LOAD_DEVICES = True`.

## 1. Choose scope and require approval

Replace `YOUR_TRAINING_WAREHOUSE` with the actual Warehouse item name.
Keep `ALLOW_STAGING_WRITE = False` until the facilitator has confirmed the
Lakehouse, Warehouse, selected tables, permissions, and no competing writers.
Then set it to `True` and run the notebook from the top. The name is not a
connection credential; `TrainingWarehouse` is only an example name.

```python
WAREHOUSE_NAME = "YOUR_TRAINING_WAREHOUSE"
LOAD_ORDERS = True
LOAD_DEVICES = False
ALLOW_STAGING_WRITE = False

if not ALLOW_STAGING_WRITE:
    raise RuntimeError(
        "Safety stop: confirm the isolated Warehouse and selected staging "
        "targets with the facilitator, then enable ALLOW_STAGING_WRITE."
    )
if not WAREHOUSE_NAME.strip() or WAREHOUSE_NAME == "YOUR_TRAINING_WAREHOUSE":
    raise ValueError("Set WAREHOUSE_NAME to the approved Warehouse item name.")
if "." in WAREHOUSE_NAME:
    raise ValueError("Enter the Warehouse item name only, not a three-part table name.")
if not LOAD_ORDERS and not LOAD_DEVICES:
    raise ValueError("Select orders, devices, or both.")
```

The safety flag is a deliberate teaching stop, not proof the chosen resources
are correct. Use an actual item name in the **same workspace as the attached
Lakehouse**; ask the facilitator if cross-workspace access is required.

## 2. Define explicit source and destination contracts

These projections select exactly what the Warehouse staging tables expect,
not the wider Silver or quarantine schema. Batch IDs and counts are specific
to the supplied micro fixtures. The two tables are separate writes.

```python
from decimal import Decimal
from pyspark.sql import functions as F
import com.microsoft.spark.fabric
from com.microsoft.spark.fabric.Constants import Constants

contracts = []
if LOAD_ORDERS:
    contracts.append({
        "label": "orders",
        "source": "s04_order_lines_transfer",
        "target": f"{WAREHOUSE_NAME}.stg.s04_accepted_order_line",
        "batch": "s04-orders-001",
        "columns": [
            "batch_id", "order_id", "line_number", "customer_id",
            "customer_name", "sku", "quantity", "unit_price", "line_amount",
        ],
        "rows": 3,
    })
if LOAD_DEVICES:
    contracts.append({
        "label": "devices",
        "source": "s04_device_daily_transfer",
        "target": f"{WAREHOUSE_NAME}.stg.s04_device_daily",
        "batch": "s04-devices-001",
        "columns": [
            "batch_id", "reading_date", "device_id", "reading_count",
            "min_temperature_c", "max_temperature_c", "avg_temperature_c",
        ],
        "rows": 2,
    })
```

## 3. Check all selected sources and destinations before any write

Read each persisted transfer table, not a variable left in another notebook.
Check the full selected source's batch, count, key uniqueness, and teaching
total. Reading the Warehouse table proves it exists and is empty **at this
point**. It does not lock the target; the facilitator must prevent competing
writers throughout the exercise.

```python
sources = {}
for contract in contracts:
    source = spark.table(contract["source"]).select(*contract["columns"])
    if source.count() != contract["rows"]:
        raise ValueError(f"{contract['source']}: unexpected row count.")
    if source.filter(
        F.col("batch_id").isNull() | (F.col("batch_id") != contract["batch"])
    ).limit(1).count():
        raise ValueError(f"{contract['source']}: unexpected batch.")
    keys = (
        ["order_id", "line_number"]
        if contract["label"] == "orders" else ["device_id", "reading_date"]
    )
    if source.groupBy(*keys).count().filter(F.col("count") != 1).limit(1).count():
        raise ValueError(f"{contract['source']}: duplicate business key.")
    if contract["label"] == "orders":
        total = source.agg(F.sum("line_amount")).first()[0]
        if total != Decimal("296.00"):
            raise ValueError("Unexpected accepted-line total.")
    else:
        total = source.agg(F.sum("reading_count")).first()[0]
        if total != 4:
            raise ValueError("Expected summaries for four accepted readings.")

    stage = spark.read.synapsesql(contract["target"]).select(*contract["columns"])
    if stage.limit(1).count():
        raise RuntimeError(
            f"{contract['target']} is not empty. Stop; ask the facilitator "
            "to inspect the existing data before any retry."
        )
    sources[contract["label"]] = source
    print(f"Ready: {contract['source']} -> {contract['target']}")
```

These fixture checks are not a full production validation framework. Keep the
source tables unchanged from preflight through the completed write and verify
the expected business rows and quarantine policy before publication.

## 4. Copy to staging and read back

The connector uses `append` because the Warehouse tables already exist.
Preflight requires them to be empty; the notebook does not use overwrite,
delete, or automatically clear data. Each successful write is followed by
a bidirectional comparison of all business columns.

```python
for contract in contracts:
    source = sources[contract["label"]]
    source.write.mode("append").synapsesql(contract["target"])
    staged = spark.read.synapsesql(contract["target"]).select(*contract["columns"])
    if (
        source.exceptAll(staged).limit(1).count()
        or staged.exceptAll(source).limit(1).count()
    ):
        raise RuntimeError(
            f"Read-back mismatch for {contract['target']}; stop before publication."
        )
    print(f"Verified {contract['rows']} rows in {contract['target']}.")
    staged.show(truncate=False)
```

On success, orders staging contains three rows totaling 296.00; devices staging
contains two rows representing four accepted readings. These are **staging**
results, not Gold. Continue to the matching section of
[lesson 04](04_warehouse_gold.md) and run its publication T-SQL cell against
the primary Warehouse; then query Gold to verify the result.

## Failure, retries, and separate transactions

Do not rerun the write blindly. The connector's append is not idempotent and a
failed or interrupted write can leave an unknown or partial result. If one
selected destination succeeds and the other fails, the first is not rolled back.
Stop before publication; have the facilitator inspect **both** staging tables
and connector execution evidence. Use the reviewed batch-specific cleanup in
lesson 04 only after confirming the isolated target and approving removal;
never clear or overwrite Gold. Once the selected staging table is confirmed
empty, rerun with the appropriate selections.

The notebook does not provide an atomic transaction spanning Lakehouse,
Warehouse staging, and Gold. If the connector is unavailable or unapproved,
label this path blocked; use the separately approved copy-activity route in
lesson 04 instead. A successful staging write does not prove Gold publication,
model freshness, or consumer access.

**Reference:** [Spark connector for Fabric Data Warehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/spark-data-warehouse-connector).
Live connector execution and tenant support require rehearsal.
