# Spark RDD vs DataFrame

Resources for the FutureX Skills video **"Spark RDD vs DataFrame: What's the Difference? (Explained Simply)"**.

| File | What it is |
|---|---|
| [`spark-rdd-vs-dataframe.ipynb`](spark-rdd-vs-dataframe.ipynb) | One question answered with the RDD API and with a DataFrame: partitions, lineage, shuffle, and the optimized plan |

## Run it
Open [Google Colab](https://colab.research.google.com), **File → Upload notebook** (or open it from GitHub), and
run the cells from the top. PySpark comes preinstalled in Colab. Tested with PySpark 4.0 in local mode.
Note: on Spark Connect and many serverless notebooks the RDD cells fail by design, because only the DataFrame API
is available there.

## In short
| | RDD | DataFrame |
|---|---|---|
| Level | low-level engine | high-level table |
| Structure | records | rows + schema |
| Optimizer | none: you tune it | Catalyst |
| Serverless / Spark Connect | often not available | always there |
