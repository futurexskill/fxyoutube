# Databricks notebook source
# MAGIC %md
# MAGIC # Task: check_quality
# MAGIC After the pipeline runs: how many rows of today's file reached silver? The answer is passed on as **task values**,
# MAGIC so the next tasks (the if/else condition) can use it.

# COMMAND ----------

dbutils.widgets.text("day", "4")
day = int(dbutils.widgets.get("day"))
S = "workspace.shop"
if day == 0:   # started by a file arrival: check the newest file that reached bronze
    day = spark.sql(f"""SELECT max(int(regexp_extract(source_file, 'orders_day([0-9]+)[.]csv', 1))) AS d
                        FROM {S}.orders_bronze""").first().d

landed_ids = [r.order_id for r in spark.sql(f"""
    SELECT DISTINCT try_cast(order_id AS INT) AS order_id
    FROM {S}.orders_bronze WHERE source_file LIKE '%orders_day{day}.csv'""").collect()]
landed = spark.sql(f"SELECT count(*) AS n FROM {S}.orders_bronze WHERE source_file LIKE '%orders_day{day}.csv'").first().n
kept = spark.table(f"{S}.orders_silver").where(f"order_id IN ({','.join(str(i) for i in landed_ids if i is not None) or 'NULL'})").count()
dropped = landed - kept
print(f"day {day}: landed {landed}, kept {kept}, dropped {dropped}")

# COMMAND ----------

dbutils.jobs.taskValues.set(key="day", value=day)
dbutils.jobs.taskValues.set(key="landed", value=landed)
dbutils.jobs.taskValues.set(key="kept", value=kept)
dbutils.jobs.taskValues.set(key="dropped", value=dropped)
