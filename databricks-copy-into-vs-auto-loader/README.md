# Auto Loader vs COPY INTO: incremental ingestion in Databricks

Resources for the FutureX Skills video on loading files incrementally with COPY INTO and Auto Loader.

| File | What it is |
|---|---|
| [`databricks-copy-into-vs-auto-loader.ipynb`](databricks-copy-into-vs-auto-loader.ipynb) | The full notebook from the video, plus exercises with solutions. Tested end to end on Databricks Free Edition (serverless) |

## Run it on Databricks Free Edition
1. Sign up for Databricks Free Edition (free, no cloud account needed).
2. In your workspace: **Workspace → Import → URL**, and paste
   `https://raw.githubusercontent.com/futurexskill/fxyoutube/main/databricks-copy-into-vs-auto-loader/databricks-copy-into-vs-auto-loader.ipynb`
   (or download the file and import it).
3. Attach **Serverless** compute and run the cells from the top. The first cell creates a Unity Catalog volume,
   `workspace.default.landing`, where the daily files land.

## What you'll build
- Daily CSV files landing in a Unity Catalog volume
- **COPY INTO**: an idempotent SQL load that skips files it has already loaded (and what `force = true` does)
- **Auto Loader** (`cloudFiles`): a stream with a checkpoint, run with `trigger(availableNow=True)` on serverless
- **Schema evolution**: a new column arrives (`addNewColumns` stops once, then adds it) and a bad value goes to `_rescued_data`
- **Side by side**: the same files in both tables, and when to use each one

## Exercises
Below the lab you'll find two exercises per step. They use their own folder (`orders_ex`) and tables (`..._ex`),
so the lab's numbers never change. Try each one before you open its solution.

## Exam note
COPY INTO and Auto Loader are part of the Data Ingestion objectives of the Databricks Certified Data Engineer
Associate exam. The exam-style questions in the video are original practice questions, not real exam questions.

More: https://futurexskills.com
