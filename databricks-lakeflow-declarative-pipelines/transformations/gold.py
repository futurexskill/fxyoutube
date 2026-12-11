# Gold: business-ready tables for BI and analytics.
from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.materialized_view(comment="Revenue and order count per day")
def daily_revenue():
    return (spark.read.table("orders_silver")
            .groupBy("order_date")
            .agg(F.sum("amount").alias("revenue"), F.count("*").alias("orders")))
