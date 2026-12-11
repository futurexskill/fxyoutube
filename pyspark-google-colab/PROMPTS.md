# Spark 4 on Google Colab: the prompts

Paste these into any AI assistant, one at a time, then paste each answer into a new Colab cell.

1. Write a short Google Colab cell (2 lines) that prints the installed Java version with !java -version and the installed PySpark version. Reply with only the code block.

2. Write PySpark code for Google Colab that creates a SparkSession with the app name "colab-spark", then prints the Spark version and the master URL. Keep it short, no comments. Reply with only the code block.

3. Write a Colab cell that downloads https://raw.githubusercontent.com/futurexskill/bigdata/refs/heads/master/retailstore.csv with wget and shows the first 5 lines of the file. Keep it short, no comments. Reply with only the code block.

4. Read retailstore.csv into a Spark DataFrame called df with a header row and an inferred schema, then print the schema and show the rows. Keep it short, no comments. Reply with only the code block.

5. Using df, show the number of customers and the average Salary per Country, with the average rounded to 2 decimals. Keep it short, no comments. Reply with only the code block.

6. Register df as a temporary view called retail and use spark.sql to count purchases (Purchased = 'Y') per Country. Keep it short, no comments. Reply with only the code block.
