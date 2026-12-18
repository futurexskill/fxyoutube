# Databricks notebook source
# MAGIC %md
# MAGIC # Lakeflow Jobs: setup and checks
# MAGIC A regular notebook next to the job. It prepares the two tables the job writes to, and after each job run it checks the results.
# MAGIC It builds on the shop pipeline: `shop_pipeline`, the landing volume and the bronze/silver/gold tables must already exist.

# COMMAND ----------

S = "workspace.shop"
LANDING = "/Volumes/workspace/shop/landing"

def count(t):
    return spark.table(f"{S}.{t}").count()

def revenue():                                     # sorted by day, so the printout reads in order
    return dict(sorted((str(r.order_date), float(r.revenue)) for r in spark.table(f"{S}.daily_revenue").collect()))

def countries():
    return dict(sorted((r.country, float(r.revenue)) for r in spark.table(f"{S}.country_revenue").collect()))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 1: where we start
# MAGIC The pipeline has processed days 1 to 3. The job will add day 4 and day 5.

# COMMAND ----------

print("orders_bronze:", count("orders_bronze"), "| orders_silver:", count("orders_silver"))
assert count("orders_bronze") == 13 and count("orders_silver") == 10, "build and run the shop pipeline first (days 1-3)"

spark.sql(f"DROP TABLE IF EXISTS {S}.job_issues")
spark.sql(f"CREATE TABLE {S}.job_issues (day INT, dropped INT, run_id STRING, logged_at TIMESTAMP)")
spark.sql(f"DROP TABLE IF EXISTS {S}.country_revenue")
spark.sql(f"CREATE TABLE {S}.country_revenue (country STRING, revenue DECIMAL(20,2), orders BIGINT, updated_at TIMESTAMP)")
for f in ["orders/orders_day4.csv", "orders/orders_day5.csv", "orders/orders_day6.csv", "_state"]:
    dbutils.fs.rm(f"{LANDING}/{f}", True)         # re-runnable
print("part 1 ok: ready for the job")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 2: after the first job run (day 4)
# MAGIC `land_orders` → `refresh_pipeline` → `check_quality`. Two clean orders.

# COMMAND ----------

print("orders_bronze:", count("orders_bronze"), "| orders_silver:", count("orders_silver"))
assert count("orders_bronze") == 15 and count("orders_silver") == 12
print("daily_revenue:", revenue())
assert revenue()["2026-12-04"] == 100.0
print("part 2 ok")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Exercises: your first job
# MAGIC 1. Which task values did `check_quality` set in this run? Find them in the task run.
# MAGIC 2. Which task took the longest? Use the run's **Timeline** tab.
# MAGIC 3. How many rows came from each landed file? Query `orders_bronze` (solution below).

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT regexp_extract(source_file, 'orders_day[0-9]+[.]csv', 0) AS file, count(*) AS rows
# MAGIC FROM workspace.shop.orders_bronze
# MAGIC GROUP BY ALL
# MAGIC ORDER BY file

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 3: after adding if/else and for each
# MAGIC Run the job with `day=4` again: nothing new lands, nothing is dropped, `log_issue` is skipped, and `country_reports`
# MAGIC fills the country table.

# COMMAND ----------

print("job_issues:", count("job_issues"), "| country_revenue:", countries())
assert count("job_issues") == 0
assert countries() == {"IN": 190.0, "UK": 215.0, "SG": 80.0, "US": 260.0}
print("day 4 ok")

# COMMAND ----------

# MAGIC %md
# MAGIC Now run the job with `day=5`: one order has a negative amount, so silver drops it and the **true** branch runs.

# COMMAND ----------

print("orders_bronze:", count("orders_bronze"), "| orders_silver:", count("orders_silver"))
assert count("orders_bronze") == 18 and count("orders_silver") == 14
assert revenue()["2026-12-05"] == 40.0
issues = [(r.day, r.dropped) for r in spark.table(f"{S}.job_issues").collect()]
print("job_issues:", issues, "| country_revenue:", countries())
assert issues == [(5, 1)]
assert countries() == {"IN": 215.0, "UK": 215.0, "SG": 80.0, "US": 260.0}
print("day 5 ok")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Exercises: branching and loops
# MAGIC 1. What did `log_issue` write? Query `job_issues`, and compare its `run_id` with the run in the Runs list.
# MAGIC 2. Which day 5 order did silver drop, and why? (solution below)
# MAGIC 3. Open the `country_reports` run: how many iterations ran, with which inputs, and how many at the same time?

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM workspace.shop.job_issues

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, customer_id, amount
# MAGIC FROM workspace.shop.orders_bronze
# MAGIC WHERE source_file LIKE '%orders_day5.csv'
# MAGIC   AND try_cast(order_id AS INT) NOT IN (SELECT order_id FROM workspace.shop.orders_silver)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Exercises: retries and repair runs
# MAGIC 1. Find the marker files `land_orders` left behind: one per run with `flaky=true` (solution below).
# MAGIC 2. Open the repaired run: how do you see the original attempt and the repair?
# MAGIC 3. In the run that retried by itself, how many attempts did `land_orders` make, and how long was the wait between them?

# COMMAND ----------

display(dbutils.fs.ls(f"{LANDING}/_state"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 4: file arrival
# MAGIC With the file-arrival trigger on `landing/orders/` and the job parameter `day=0`, landing a file is enough: the job starts by itself.
# MAGIC (If this notebook sat idle while the job ran, run the first cell again: an idle session forgets `LANDING` and the helpers.)

# COMMAND ----------

dbutils.fs.put(f"{LANDING}/orders/orders_day6.csv",
               "order_id,customer_id,order_date,amount\n18,C3,2026-12-06,55.00\n", True)
display(dbutils.fs.ls(f"{LANDING}/orders"))

# COMMAND ----------

# MAGIC %md
# MAGIC Once the triggered run has finished:

# COMMAND ----------

print("orders_bronze:", count("orders_bronze"), "| orders_silver:", count("orders_silver"))
assert count("orders_bronze") == 19 and count("orders_silver") == 15
assert countries()["SG"] == 135.0
print("part 4 ok")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Exercises: triggers
# MAGIC 1. Which day did `check_quality` check in the triggered run, and where did that number come from?
# MAGIC 2. In the Runs list, how can you tell a triggered run from one you started yourself?
# MAGIC 3. Find the day 6 order in `orders_bronze`, with the file it came from (solution below).

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT order_id, customer_id, amount, source_file
# MAGIC FROM workspace.shop.orders_bronze
# MAGIC WHERE source_file LIKE '%orders_day6.csv'

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 5: run history in SQL
# MAGIC The system tables keep the history of every job run. `system.lakeflow.jobs` has one row per change to a job, so we keep
# MAGIC only each job's latest row and skip deleted jobs. The data arrives with a delay of several minutes, so the newest runs may not be there yet.

# COMMAND ----------

# MAGIC %sql
# MAGIC WITH jobs AS (
# MAGIC   SELECT * FROM system.lakeflow.jobs
# MAGIC   QUALIFY row_number() OVER (PARTITION BY workspace_id, job_id ORDER BY change_time DESC) = 1
# MAGIC )
# MAGIC SELECT t.run_id, t.result_state, t.trigger_type, t.period_start_time, t.period_end_time
# MAGIC FROM system.lakeflow.job_run_timeline t
# MAGIC JOIN jobs j USING (workspace_id, job_id)
# MAGIC WHERE j.name = 'shop_daily' AND j.delete_time IS NULL AND t.result_state IS NOT NULL
# MAGIC ORDER BY t.period_start_time DESC
# MAGIC LIMIT 20

# COMMAND ----------

# MAGIC %md
# MAGIC ### Exercises: monitoring
# MAGIC 1. How many runs of `shop_daily` ended in each state? Use the system tables (solution below).
# MAGIC 2. Find the run that failed, and read its error without opening the notebook.
# MAGIC 3. Set `country_reports` to run 4 iterations at a time, run the job, and compare the For each duration.

# COMMAND ----------

# MAGIC %sql
# MAGIC WITH jobs AS (
# MAGIC   SELECT * FROM system.lakeflow.jobs
# MAGIC   QUALIFY row_number() OVER (PARTITION BY workspace_id, job_id ORDER BY change_time DESC) = 1
# MAGIC )
# MAGIC SELECT t.result_state, count(DISTINCT t.run_id) AS runs
# MAGIC FROM system.lakeflow.job_run_timeline t
# MAGIC JOIN jobs j USING (workspace_id, job_id)
# MAGIC WHERE j.name = 'shop_daily' AND j.delete_time IS NULL AND t.result_state IS NOT NULL
# MAGIC GROUP BY ALL
