# PySpark in Google Colab: free Spark 4 setup and your first DataFrame

Resources for the FutureX Skills video **"PySpark in Google Colab: Free Spark 4 Setup + Your First DataFrame"**.

| File | What it is |
|---|---|
| [`pyspark-google-colab.ipynb`](pyspark-google-colab.ipynb) | The 6-cell notebook from the video |
| [`PROMPTS.md`](PROMPTS.md) | The 6 prompts used to generate each cell with an AI assistant |

## Run it
1. Open [Google Colab](https://colab.research.google.com) and choose **File → Upload notebook**, or
   **File → Open notebook → GitHub** and paste this repository's URL.
2. Run the cells from the top. Colab already has Java and PySpark 4, so there is nothing to install
   (no `findspark`, no manual Java or Spark download).

## What you'll build
- Check the preinstalled Java and PySpark versions
- Start a `SparkSession` in local mode (`local[*]`)
- Download a small retail CSV and read it into a DataFrame with an inferred schema
- `groupBy` + `agg`: customers and average salary per country (and why `avg` skips nulls)
- The same data with Spark SQL through a temporary view
