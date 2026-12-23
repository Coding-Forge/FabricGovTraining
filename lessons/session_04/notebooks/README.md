# Session 04: Importable learning notebooks

Complete [mandatory pre-delivery setup](../prerequisites.md) before class.
The presenter must check completion with the customer 3-5 business days before
delivery and reconfirm on the preceding business day. Import/attachment/access
checks belong to that preparation, not the first minutes of class.

## Choose the notebook

| Sequence | Participant | Presenter/recovery | Purpose |
| --- | --- | --- | --- |
| 1. Warm-up | [Notebook 101 starter](00_notebook_101_starter.ipynb) | [Completed solution](00_notebook_101_solution.ipynb) | State, Python basics, Spark, Spark SQL, safe persistence; three short practice cells |
| 2. Tool choice | [Use-cases starter](01_notebook_use_cases_starter.ipynb) | [Completed solution](01_notebook_use_cases_solution.ipynb) | Choose notebook, Warehouse SQL, or a hybrid from the requirement |
| 3. Nested orders | [Orders starter](02_nested_json_orders_starter.ipynb) | [Completed solution](02_nested_json_orders_solution.ipynb) | Parse nested order documents and separate accepted/quarantined lines |
| 4. Device telemetry | [Telemetry starter](03_device_telemetry_starter.ipynb) | [Completed solution](03_device_telemetry_solution.ipynb) | Clean device events and build daily summaries |
| 5. Warehouse Gold | [Gold starter](04_warehouse_gold_starter_t-sql.ipynb) | [Completed solution](04_warehouse_gold_solution_t-sql.ipynb) | Transfer, validate, and publish notebook-prepared data |
| 6. Exploration | [Exploration starter](05_exploration_and_visualization_starter.ipynb) | [Completed solution](05_exploration_and_visualization_solution.ipynb) | Profile source data and interpret visual evidence |
| 7. Data Wrangler | [Wrangler starter](06_data_wrangler_starter.ipynb) | [Completed solution](06_data_wrangler_solution.ipynb) | Inspect generated transformations and validate full-batch results |
| 8. Silver design | [Column-design starter](07_silver_column_design_starter.ipynb) | [Completed solution](07_silver_column_design_solution.ipynb) | Choose explicit Silver and Gold contracts |
| 9. PySpark reference | [Function-guide starter](08_pyspark_function_reference_starter.ipynb) | [Completed solution](08_pyspark_function_reference_solution.ipynb) | Look up common Spark APIs and their boundaries |
| 10. Main lab | [Realistic lab starter](09_realistic_data_lab_starter.ipynb) | [Completed solution](09_realistic_data_lab_solution.ipynb) | Complete scenario pipeline with three short practice checkpoints |
| 11. Independent challenge | [Challenge starter](10_independent_challenge_starter.ipynb) | [Completed solution](10_independent_challenge_solution.ipynb) | Read-only analysis of a different device/two dates; two code tasks and an interpretation |
| 12. Git | [Git starter](11_git_and_fabric_notebooks_starter.ipynb) | [Completed solution](11_git_and_fabric_notebooks_solution.ipynb) | Review and version Fabric notebook changes |
| 13. VS Code | [VS Code starter](12_vscode_connected_authoring_starter.ipynb) | [Completed solution](12_vscode_connected_authoring_solution.ipynb) | Author locally and verify execution on Fabric |

The package contains **28 notebooks: 13 lesson starter/solution pairs, plus a
separate repair pair**: [troubleshooting starter](notebook_troubleshooting_starter.ipynb)
and [solution](notebook_troubleshooting_solution.ipynb). The repair pair supports
Notebook 101 and is intentionally unnumbered so it cannot be confused with
lesson 01. There is also one shared
[Warehouse staging notebook](notebook_warehouse_staging.ipynb), for **29
notebooks total**.

For the micro-fixture Warehouse lesson, lesson 04's T-SQL notebook reads the
Lakehouse SQL analytics endpoint and stages the orders/device results before
Gold publication. The shared PySpark staging notebook is an **alternative**
connector demonstration, not a prerequisite. Use only one transfer route for
each batch. Neither route is the realistic main-lab transfer.

Notebooks are generated from their matching Markdown handouts. Most Python
fences become code cells; the lesson 04 pair instead uses executable T-SQL
cells against a primary Warehouse. Other SQL, shell examples, prompts, and
discussion questions remain Markdown. In warm-up/main/challenge starters,
`NotImplementedError` marks a practice cell to complete. Replace that cell with
your answer; the adjacent Markdown describes the task. Solutions fill those
cells but preserve the same safety controls and core transformations.
Other lesson pairs are guided walkthroughs/reference notebooks, so their code
and reading content are supplied in both versions. Use the Markdown prompts to
pause, explain, and discuss before running cells. The repair starter has three
actual, labeled bugs; do not start it with Run all before understanding those
intentional failures.

## Import and prepare before delivery

1. Download/extract the supplied Session 04 snapshot, keeping the matching
   handouts and datasets. The v1.0.0 Session 03 release does not contain these.
2. Use the workspace's notebook import action to import the desired `.ipynb`.
   Import starter and solution as **different notebook items** if both are
   needed; do not overwrite a participant's work.
3. For PySpark notebooks, confirm **PySpark** and attach the assigned default
   training Lakehouse. For lesson 04, create or use the assigned training
   Warehouse, add it as a notebook data source, and set it as primary. Locate
   the Lakehouse SQL analytics endpoint and use the actual Lakehouse and schema
   names in the source queries. The files contain no customer resource IDs;
   verify attachments, access, endpoint synchronization, and language.
4. Create `session_04` under Lakehouse **Files** and upload the entire
   `lessons/session_04/artifacts/data` folder into it, preserving its structure.
   Confirm the files are under `Files/session_04/data/`, including the scenario
   sources, manifest, and answer keys. Notebook 101 creates its own four in-memory rows;
   the repair/main notebooks read the pre-staged scenario sources. The challenge
   reads persisted main-lab tables after that notebook succeeds.
5. Rehearse the in-scope **solutions** in the approved environment, then test the
   intended starter experience and actual participant access. Raw source and
   Warehouse copy activities remain separately preconfigured prerequisites.

Keep the [Notebook 101 handout](../00_notebook_101.md) and
[main-lab handout](../09_realistic_data_lab.md) open alongside the imported items.
Use the [survival guide](../notebook_survival_guide.md) for path/error/context
checks and the [challenge handout](../10_independent_challenge.md) for its rubric.
Relative Markdown links are repository/package links, not Fabric resource links;
they might not navigate correctly inside an imported notebook.

## Safety and execution

- **Warm-up:** Writes/read-back are skipped by default. After facilitator
  approval, `ALLOW_TRAINING_WRITE=True` creates only a new learner-named
  `s04_101_...` table using `errorifexists`. Follow the handout's separate
  restart/read-back sequence; do not change the mode to bypass an existing target.
- **Repair:** No writes or deletes. Work through the error cells individually,
  explain each fix, then restart your own session and run the repaired version
  from the top. An unexpected setup/access failure is not an exercise bug.
- **Optional Spark staging:** The shared notebook stops by default. After approval,
  it appends selected micro-fixture results to empty existing staging tables
  and reads them back. It does not create tables, clear data, or publish Gold.
  Fabric Runtime 2.0 and supported interactive connector access are required.
- **Main lab:** `RUN_TRAINING_LAB=False` stops execution before source work or
  writes in **both** variants. Review the later `s04_lab_` snapshot replacements,
  verify the default Lakehouse with the facilitator, and only then enable it.
  Complete practice checkpoints before declaring the notebook successful.
- **Warehouse SQL:** The lesson 04 T-SQL notebook uses the Warehouse as primary
  and reads the Lakehouse SQL endpoint. Inspect source and empty staging first;
  its staging inserts, DDL, and publication have per-cell approval stops.
  Verify staging before publication and Gold afterward. Use one writer and do
  not blindly retry a failed or timed-out insert.
- **Challenge:** Read-only, with two intentional starter practice stops.
  Complete the main notebook first; no Warehouse publication is required.
  The separate solution includes the presenter answer key, not learner evidence.

No notebook installs packages, embeds secrets, or carries saved execution
outputs. Do not share a later executed copy without reviewing outputs and
metadata for sensitive content.

## First real-workspace test

Use the supplied matching snapshot and record actual results in an approved
customer location. Offline validation does not establish any step below.

1. Complete [pre-delivery setup](../prerequisites.md), verify the uploaded folder
   structure and participant identity/access, and check source/answer keys.
   Record cloud, runtime, assigned workspace/Lakehouse/Warehouse, and snapshot.
2. Import the in-scope starter/solution items as separate notebooks, select
   PySpark, and verify the default Lakehouse and runtime. Record actual
   import/attachment behavior.
3. Run the warm-up solution with writes off, then complete the starter tasks.
   Rehearse the optional fresh-target write and restart/read-back sequence only
   with approval; keep writing off on the read-back rerun.
4. Run repair setup, demonstrate each expected starter error individually, and
   verify the repaired/solution notebook from a fresh session. Unexpected setup,
   access, or runtime errors are real blockers, not intentional exercise errors.
5. Review the main solution's default safety stop and overwrite scope. After
   approval, enable the lab and run in order, including full-data comparisons,
   charts, and Data Wrangler. Test the starter's three practice stops separately.
   Record actual source/accepted/rejected/transfer results.
6. Separately execute the prepared Warehouse staging copies and reviewed
   Warehouse SQL. Verify Gold counts/business results, rerun behavior, and
   consumer access. A green notebook alone does not complete this step.
   For the micro-fixture route, rehearse lesson 04's T-SQL handoff and
   publication on the intended isolated Warehouse. Rehearse the separate
   connector staging notebook only if it is included as an alternative.
7. Attempt the [independent challenge](../10_independent_challenge.md), then
   verify the solution's two daily summaries, zero-rejection day, and explanation
   after a fresh session. This tests reasoning, not just replaying guided cells.
8. Rehearse [Git versioning/review](../11_git_and_fabric_notebooks.md) using the
   separate private practice repository/workspace and read-only notebook copy.
   Record commit/PR and both sync directions, or label unsupported steps blocked.
9. If included, rehearse [VS Code connected authoring](../12_vscode_connected_authoring.md):
   actual cloud sign-in, download, Microsoft Fabric Runtime execution with
   Fabric run evidence, Publish, Update Notebook, and separate Git commit.

Keep actual run references, discrepancies, resolutions, and skipped/blocked
steps. Do not equate imported with executable, published with committed, or
presenter success with participant access. No cleanup/reset is automatic.

## Maintain and verify

Each numbered handout from `00` through `12` is the source for its matching
starter/solution pair. `<!-- practice: ... -->` markers identify the Notebook
101 and main-lab answer cells replaced with starter prompts. The three repair
exercises, independent challenge setup/answer key, and lesson 04's selected
T-SQL cells and safety stops are defined in the notebook builder.

```bash
python lessons/session_04/artifacts/build_notebooks.py
python lessons/session_04/artifacts/validate_examples.py
```

Edit sources and rebuild all 29 notebooks, rather than editing only a
generated solution. Offline checks cover notebook structure, code syntax,
source/solution parity, intentional starter differences, write controls, and
local documentation links. They do not prove Fabric import, Spark execution,
Data Wrangler, permissions, or Warehouse copy/SQL support. Record those results
during the customer rehearsal.
