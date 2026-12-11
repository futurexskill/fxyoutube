-- Hive partitioning. Start the Hive shell with:  hive
-- Replace YOUR_USER with your Linux user name on the cluster (the output of: echo $USER).

CREATE DATABASE IF NOT EXISTS futurex;
USE futurex;

-- 1. A plain external table over the CSV folder (one folder, every query scans all of it)
CREATE EXTERNAL TABLE retailcustext_large (
  customerid INT, age INT, salary FLOAT, gender STRING, country STRING)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
LOCATION '/user/YOUR_USER/retailcust/'
TBLPROPERTIES ("skip.header.line.count"="1");

SELECT * FROM retailcustext_large LIMIT 10;
SELECT count(*) FROM retailcustext_large;
SELECT count(*) FROM retailcustext_large WHERE country = 'Germany';   -- note the time taken

-- 2. Allow dynamic partitions (Hive creates one folder per country value while inserting)
SET hive.exec.dynamic.partition=true;
SET hive.exec.dynamic.partition.mode=nonstrict;

-- 3. The partitioned table: the partition column (country) is NOT in the column list
CREATE EXTERNAL TABLE retailcustext_large_partitioned (
  customerid INT, age INT, salary FLOAT, gender STRING)
PARTITIONED BY (country STRING)
LOCATION '/user/YOUR_USER/retailcust-partitioned/';

INSERT INTO TABLE retailcustext_large_partitioned PARTITION (country)
SELECT customerid, age, salary, gender, country FROM retailcustext_large;

SELECT count(*) FROM retailcustext_large_partitioned;
SELECT count(*) FROM retailcustext_large_partitioned WHERE country = 'Germany';   -- reads one folder only
SHOW PARTITIONS retailcustext_large_partitioned;
