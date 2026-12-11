# PySpark joins on Databricks: broadcast, anti and cross joins

Resources for the FutureX Skills video **"PySpark Joins Explained: Broadcast, Anti and Cross Joins | Hands-On Lab (Databricks)"**.

| File | What it is |
|---|---|
| [`pyspark-dataframe-joins.ipynb`](pyspark-dataframe-joins.ipynb) | The DataFrame operations notebook with exercises and solutions. Joins are part 2 |

Tested on Databricks Free Edition, 2026-12-10 (serverless). Small data you can check by eye; every number is asserted.
The emails in the sample data are made up.

## Run it on Databricks Free Edition
1. Sign up for Databricks Free Edition (free, no cloud account needed).
2. **Workspace → Import → URL**, paste
   `https://raw.githubusercontent.com/futurexskill/fxyoutube/main/pyspark-joins-databricks/pyspark-dataframe-joins.ipynb`
   (or download the file and import it).
3. Attach **Serverless** compute, run the first cell (it builds `orders` and `customers`), then **2. Joins**.

## What you'll build
- Inner vs left join (5 vs 6 rows), a join on two columns, and a cross join (3 × 4 = 12 rows)
- A **broadcast join** with `F.broadcast`, and `explain()` showing `BroadcastHashJoin` in the plan
- A **left anti join** to find orders whose customer doesn't exist, and a full outer join
- Bonus parts: shaping columns, unions and duplicates, aggregations, and which Spark settings serverless lets you change

## Exam note
Joins and Spark tuning settings are part of the Databricks Certified Data Engineer Associate exam. The exam-style
question in the video is an original practice question, not a real exam question.

More: https://futurexskills.com
