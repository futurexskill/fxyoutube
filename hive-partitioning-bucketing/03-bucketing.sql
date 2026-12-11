-- Hive bucketing: hash(customerid) decides which of the 20 files a row goes to.
-- Replace YOUR_USER with your Linux user name on the cluster.
USE futurex;

CREATE EXTERNAL TABLE retailcustext_large_bucketed (
  customerid INT, age INT, salary FLOAT, gender STRING, country STRING)
CLUSTERED BY (customerid) INTO 20 BUCKETS
LOCATION '/user/YOUR_USER/retailcust-bucketed/';

FROM retailcustext_large
INSERT INTO TABLE retailcustext_large_bucketed
SELECT customerid, age, salary, gender, country;

SELECT * FROM retailcustext_large_bucketed WHERE customerid = 1000;
-- Sampling: read one bucket out of 20
SELECT count(*) FROM retailcustext_large_bucketed TABLESAMPLE (BUCKET 1 OUT OF 20 ON customerid);
