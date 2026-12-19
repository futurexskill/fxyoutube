# dea-n12-etl: one sales CSV from raw/ -> data quality gate -> Parquet in curated/, partitioned by sale_date
import sys
from awsglue.utils import getResolvedOptions
from awsglue.context import GlueContext
from awsglue.dynamicframe import DynamicFrame
from awsglue.job import Job
from awsgluedq.transforms import EvaluateDataQuality
from pyspark.context import SparkContext
from pyspark.sql import functions as F

args = getResolvedOptions(sys.argv, ["JOB_NAME", "bucket", "key"])
glue = GlueContext(SparkContext.getOrCreate())
spark = glue.spark_session
job = Job(glue)
job.init(args["JOB_NAME"], args)
print("input:", f"s3://{args['bucket']}/{args['key']}")

# 1) read the CSV and fix the types
sales = (spark.read.option("header", "true").csv(f"s3://{args['bucket']}/{args['key']}")
         .select(F.col("sale_id").cast("int").alias("sale_id"),
                 F.to_date("sale_date").alias("sale_date"),
                 F.trim("product_id").alias("product_id"),
                 F.trim("category").alias("category"),
                 F.col("amount").cast("double").alias("amount")))

# 2) data quality gate on the data AS IT ARRIVED (before anything is dropped)
rules = 'Rules = [ RowCount > 0, IsComplete "product_id", ColumnValues "amount" > 0 ]'
outcomes = EvaluateDataQuality.apply(
    frame=DynamicFrame.fromDF(sales, glue, "sales"), ruleset=rules,
    publishing_options={"dataQualityEvaluationContext": "dea_n12_sales",
                        "enableDataQualityResultsPublishing": True}).toDF()
outcomes.select("Rule", "Outcome").show(truncate=False)
failed = outcomes.filter(F.col("Outcome") != "Passed").count()
if failed:
    raise Exception(f"Data quality gate: {failed} rule(s) failed for {args['key']}, nothing written to curated/")

# 3) write Parquet, one folder per sale_date; re-running a day replaces that day only (no double counting)
spark.conf.set("spark.sql.sources.partitionOverwriteMode", "dynamic")
(sales.write.mode("overwrite").partitionBy("sale_date")
      .parquet(f"s3://{args['bucket']}/curated/sales/"))
print("rows written:", sales.count())
job.commit()
