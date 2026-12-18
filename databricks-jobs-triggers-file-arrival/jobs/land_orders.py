# Databricks notebook source
# MAGIC %md
# MAGIC # Task: land_orders
# MAGIC Lands one day of order files into the landing volume. The job passes `day` (and optionally `flaky`) as parameters.

# COMMAND ----------

dbutils.widgets.text("day", "4")                  # job parameters arrive as widgets
dbutils.widgets.text("flaky", "false")
dbutils.widgets.text("run_id", "manual")          # set in the task: {{job.run_id}}
day = int(dbutils.widgets.get("day"))
flaky = dbutils.widgets.get("flaky").lower() == "true"
run_id = dbutils.widgets.get("run_id")

LANDING = "/Volumes/workspace/shop/landing"
DAYS = {
    4: [(13, "C2", "2026-12-04", "70.00"), (14, "C3", "2026-12-04", "30.00")],
    5: [(15, "C1", "2026-12-05", "25.00"), (16, None, "2026-12-05", "15.00"), (17, "C4", "2026-12-05", "-1")],
}
print("day:", day, "| flaky:", flaky)

# COMMAND ----------

# MAGIC %md
# MAGIC `flaky=true` fails on the first attempt of each job run only: it leaves a marker file named after the run, and the
# MAGIC next attempt of the same run (a retry, or a repair run) finds it and carries on. A new run gets a new id, so it fails
# MAGIC once again. This is how we watch retries and repair runs without breaking anything real.

# COMMAND ----------

MARKER = f"{LANDING}/_state/flaky_run_{run_id}"
if flaky:
    try:
        dbutils.fs.ls(MARKER)
        print("marker found: this is a retry, carrying on")
    except Exception:
        dbutils.fs.put(MARKER, "first attempt failed here", True)
        raise RuntimeError(f"Simulated failure on the first attempt (day {day})")

# COMMAND ----------

if day == 0:                                      # file-arrival runs: the file is already there
    dbutils.notebook.exit("day=0: nothing to land")

rows = DAYS[day]
lines = ["order_id,customer_id,order_date,amount"] + [",".join("" if v is None else str(v) for v in r) for r in rows]
dbutils.fs.put(f"{LANDING}/orders/orders_day{day}.csv", "\n".join(lines) + "\n", True)
print(f"landed orders_day{day}.csv with {len(rows)} rows")
