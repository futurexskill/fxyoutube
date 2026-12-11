# Bronze: raw orders and customers, loaded incrementally with Auto Loader.
# Keep everything as it arrived (strings) plus where and when each row came from.
from pyspark import pipelines as dp
from pyspark.sql import functions as F

LANDING = "/Volumes/workspace/shop/landing"


@dp.table(comment="Raw daily order files, as they landed")
def orders_bronze():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "csv")
            .option("header", "true")
            .load(f"{LANDING}/orders/")
            .withColumn("source_file", F.col("_metadata.file_path"))
            .withColumn("ingested_at", F.current_timestamp()))


@dp.table(comment="Raw customer file")
def customers_bronze():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "csv")
            .option("header", "true")
            .load(f"{LANDING}/customers/"))
