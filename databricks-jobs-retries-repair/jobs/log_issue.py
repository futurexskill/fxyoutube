# Databricks notebook source
# MAGIC %md
# MAGIC # Task: log_issue
# MAGIC Runs only on the **true** branch of `any_dropped`. It records the problem in a table that people (or a dashboard) can check.

# COMMAND ----------

dbutils.widgets.text("day", "4")
dbutils.widgets.text("dropped", "0")              # set in the task: {{tasks.check_quality.values.dropped}}
dbutils.widgets.text("run_id", "")                # set in the task: {{job.run_id}}
day, dropped, run_id = int(dbutils.widgets.get("day")), int(dbutils.widgets.get("dropped")), dbutils.widgets.get("run_id")

spark.sql(f"""
  INSERT INTO workspace.shop.job_issues
  VALUES ({day}, {dropped}, '{run_id}', current_timestamp())""")
print(f"logged: day {day}, {dropped} row(s) dropped")
display(spark.table("workspace.shop.job_issues"))
