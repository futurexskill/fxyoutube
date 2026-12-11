# Silver: typed, trimmed, de-duplicated orders, with data-quality rules.
from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.materialized_view(comment="Clean orders: one row per order_id, valid amounts only")
@dp.expect_or_drop("valid_order_id", "order_id IS NOT NULL")
@dp.expect_or_drop("valid_amount", "amount IS NOT NULL AND amount > 0")
@dp.expect("has_customer", "customer_id IS NOT NULL")
def orders_silver():
    return (spark.read.table("orders_bronze")
            .select(F.col("order_id").cast("int").alias("order_id"),
                    F.trim("customer_id").alias("customer_id"),
                    F.to_date("order_date").alias("order_date"),
                    F.expr("try_cast(amount AS DECIMAL(10,2))").alias("amount"))
            .dropDuplicates(["order_id"]))


@dp.materialized_view(comment="Clean customers")
@dp.expect_or_drop("valid_customer_id", "customer_id IS NOT NULL")
def customers_silver():
    return (spark.read.table("customers_bronze")
            .select(F.trim("customer_id").alias("customer_id"),
                    F.initcap(F.trim("name")).alias("name"),
                    F.upper(F.trim("country")).alias("country"))
            .dropDuplicates(["customer_id"]))
