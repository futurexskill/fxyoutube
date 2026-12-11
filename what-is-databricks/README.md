# What is Databricks? Getting started with Databricks Free Edition

Resources for the FutureX Skills video **"What Is Databricks? A Beginner's Guide to Databricks and Apache Spark"**.

| File | What it is |
|---|---|
| [`first-steps-databricks-free-edition.ipynb`](first-steps-databricks-free-edition.ipynb) | A five-cell first notebook: the Spark session, a DataFrame, filter + group by, a Delta table, and SQL |

## 1. Sign up for Databricks Free Edition
1. Search for "Databricks Free Edition" and open the sign-up page on databricks.com.
2. Sign up with your email or a Google / Microsoft account. No credit card and no cloud account are needed.
3. Your workspace opens in the browser. Compute is serverless, so there is no cluster to create.

## 2. A quick tour of the workspace
- **Workspace**: your folders, notebooks and files
- **Catalog**: Unity Catalog. Free Edition gives you the catalog `workspace` with the schema `default`
- **Jobs & Pipelines**: schedule notebooks and build declarative pipelines
- **SQL Editor** and **Dashboards**: query tables with SQL and chart the results
- The **AI assistant** (the sparkle icon, or Cmd/Ctrl + I in a cell) writes and explains code from plain English

## 3. Run your first notebook
1. **Workspace → Import → URL**, paste
   `https://raw.githubusercontent.com/futurexskill/fxyoutube/main/what-is-databricks/first-steps-databricks-free-edition.ipynb`
   (or download the file and import it).
2. Click **Connect** and choose **Serverless**.
3. Run the cells from the top: the `spark` session is already there, you build a DataFrame, aggregate it, save it
   as a Delta table, and query it with SQL.

## Next
- Auto Loader vs COPY INTO: https://github.com/futurexskill/fxyoutube/tree/main/databricks-copy-into-vs-auto-loader
- Lakeflow Declarative Pipelines: https://github.com/futurexskill/fxyoutube/tree/main/databricks-lakeflow-declarative-pipelines

More: https://futurexskills.com
