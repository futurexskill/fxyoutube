# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Daily revenue report
# MAGIC Reads the cleaned orders from the pipeline labs and writes one row per day: number of orders and revenue.

# COMMAND ----------

dbutils.widgets.text("schema", "cicd_dev")
schema = dbutils.widgets.get("schema")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS workspace.{schema}")
print(f"Writing to workspace.{schema}")

# COMMAND ----------

report = spark.sql("""
    SELECT order_date,
           COUNT(*)              AS orders,
           ROUND(SUM(amount), 2) AS revenue
    FROM workspace.shop.orders_silver
    GROUP BY order_date
    ORDER BY order_date
""")
report.write.mode("overwrite").saveAsTable(f"workspace.{schema}.daily_revenue_report")
display(report)

# COMMAND ----------

# Top 3 days by revenue
display(report.orderBy("revenue", ascending=False).limit(3))
