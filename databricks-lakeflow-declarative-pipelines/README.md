# Lakeflow Declarative Pipelines (DLT): bronze, silver, gold on Databricks

Resources for the FutureX Skills video **"Lakeflow Declarative Pipelines (DLT) Hands-On Lab: Bronze, Silver, Gold"**.

| File | What it is |
|---|---|
| [`transformations/`](transformations/) | The pipeline source: `bronze.py`, `silver.py`, `gold.py` and `customer_totals.sql` |
| [`pipeline_setup.ipynb`](pipeline_setup.ipynb) | The notebook next to the pipeline: lands the daily CSV files, checks every run, then exercises with solutions |

Tested on Databricks Free Edition, 2026-12-11 (serverless, Unity Catalog schema `workspace.shop`).

## Run it on Databricks Free Edition
1. Sign up for Databricks Free Edition (free, no cloud account needed).
2. Import `pipeline_setup.ipynb`: **Workspace → Import → URL**, paste
   `https://raw.githubusercontent.com/futurexskill/fxyoutube/main/databricks-lakeflow-declarative-pipelines/pipeline_setup.ipynb`
   (or download the file and import it). Attach **Serverless** compute and run the setup cell and Part 1.
3. **Jobs & Pipelines → Create → ETL pipeline**. In its settings set the default catalog `workspace` and schema `shop`.
4. Put the four files from `transformations/` into the pipeline's transformations folder, then **Run pipeline**.
5. Back in the notebook, run the check after each pipeline run. Parts 2 and 3 land day 2 (with bad rows on purpose)
   and day 3, then you run the pipeline again.

## What you'll build
- **Bronze**: streaming tables fed by Auto Loader, every value kept as it arrived, plus the source file
- **Silver**: typed, trimmed, de-duplicated data with expectations (`expect`, `expect_or_drop`, `expect_or_fail`)
- **Gold**: materialized views in Python and SQL, ready for reports
- The next run reads only the new file; data quality numbers come from the event log

## Exam note
Declarative pipelines, the medallion architecture and expectations are part of the Databricks Certified Data Engineer
Associate exam. The exam-style question in the video is an original practice question, not a real exam question.

More: https://futurexskills.com
