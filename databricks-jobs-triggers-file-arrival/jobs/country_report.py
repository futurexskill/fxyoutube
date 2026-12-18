# Databricks notebook source
# MAGIC %md
# MAGIC # Task: country_report (inside a For each)
# MAGIC The For each task runs this notebook once per country. Each run gets its own `country` value from `{{input}}`.

# COMMAND ----------

dbutils.widgets.text("country", "IN")
country = dbutils.widgets.get("country")

spark.sql(f"""
  MERGE INTO workspace.shop.country_revenue t
  USING (
    SELECT c.country, sum(o.amount) AS revenue, count(*) AS orders
    FROM workspace.shop.orders_silver o
    JOIN workspace.shop.customers_silver c ON o.customer_id = c.customer_id
    WHERE c.country = '{country}'
    GROUP BY c.country
  ) s
  ON t.country = s.country
  WHEN MATCHED THEN UPDATE SET revenue = s.revenue, orders = s.orders, updated_at = current_timestamp()
  WHEN NOT MATCHED THEN INSERT (country, revenue, orders, updated_at)
                        VALUES (s.country, s.revenue, s.orders, current_timestamp())""")
display(spark.table("workspace.shop.country_revenue").where(f"country = '{country}'"))
