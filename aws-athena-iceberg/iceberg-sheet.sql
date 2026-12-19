-- N10 lab sheet: Athena + Apache Iceberg (run one statement at a time, Athena engine v3)
-- Replace dea-n10-ice-20261218 with your own bucket name.

-- Q01 database
CREATE DATABASE dea_n10;

-- Q02 Iceberg table (Athena creates Iceberg v2, Parquet files)
CREATE TABLE dea_n10.customers (
  id   int,
  name string,
  city string,
  tier string
)
LOCATION 's3://dea-n10-ice-20261218/customers/'
TBLPROPERTIES ('table_type' = 'ICEBERG');

-- Q03 load 10 rows
INSERT INTO dea_n10.customers VALUES
  (1, 'Asha',   'Pune',    'silver'),
  (2, 'Ben',    'Boston',  'bronze'),
  (3, 'Chen',   'Seattle', 'silver'),
  (4, 'Diya',   'Mumbai',  'bronze'),
  (5, 'Elena',  'Madrid',  'gold'),
  (6, 'Farid',  'Dubai',   'silver'),
  (7, 'Grace',  'Dublin',  'bronze'),
  (8, 'Hiro',   'Osaka',   'gold'),
  (9, 'Ines',   'Lisbon',  'silver'),
  (10, 'Jonas', 'Berlin',  'bronze');

-- Q04 read it back
SELECT * FROM dea_n10.customers ORDER BY id;

-- Q05 row-level UPDATE
UPDATE dea_n10.customers SET tier = 'gold' WHERE id = 3;

-- Q06 row-level DELETE
DELETE FROM dea_n10.customers WHERE id = 7;

-- Q07 MERGE = upsert: id 2 exists (update), id 11 is new (insert)
MERGE INTO dea_n10.customers t
USING (VALUES (2, 'Ben', 'Austin', 'gold'),
              (11, 'Kai', 'Denver', 'silver')) AS s (id, name, city, tier)
ON t.id = s.id
WHEN MATCHED THEN UPDATE SET city = s.city, tier = s.tier
WHEN NOT MATCHED THEN INSERT (id, name, city, tier) VALUES (s.id, s.name, s.city, s.tier);

-- Q08 current state
SELECT * FROM dea_n10.customers ORDER BY id;

-- Q09 every commit is a snapshot
SELECT * FROM "dea_n10"."customers$history";

-- Q10 what each snapshot did
SELECT committed_at, snapshot_id, operation, summary['added-records'] AS added,
       summary['deleted-records'] AS deleted
FROM "dea_n10"."customers$snapshots" ORDER BY committed_at;

-- Q11 time travel by snapshot id (paste the FIRST snapshot_id from Q10)
SELECT * FROM dea_n10.customers FOR VERSION AS OF <first_snapshot_id> ORDER BY id;

-- Q12 time travel by time (pick an interval that lands between your INSERT and your UPDATE, see committed_at in Q10)
SELECT * FROM dea_n10.customers
FOR TIMESTAMP AS OF (current_timestamp - interval '4' minute) ORDER BY id;

-- Q13 schema evolution: metadata only, no data files rewritten
ALTER TABLE dea_n10.customers ADD COLUMNS (email string);

-- Q14 old rows show NULL for the new column
SELECT * FROM dea_n10.customers ORDER BY id;

-- Q15 data files right now
SELECT file_path, record_count, file_size_in_bytes FROM "dea_n10"."customers$files";

-- Q16 compact even a handful of small files (default threshold is 5 files)
ALTER TABLE dea_n10.customers SET TBLPROPERTIES ('optimize_rewrite_data_file_threshold' = '1');

-- Q17 compaction
OPTIMIZE dea_n10.customers REWRITE DATA USING BIN_PACK;

-- Q18 data files after OPTIMIZE (re-run Q15)
SELECT file_path, record_count, file_size_in_bytes FROM "dea_n10"."customers$files";

-- Clean-up
-- Q19 dropping an Iceberg table in Athena also deletes its data in S3
DROP TABLE dea_n10.customers;

-- Q20
DROP DATABASE dea_n10;

-- Try it yourself: partitioned Iceberg table
-- CREATE TABLE dea_n10.customers_p (id int, name string, city string, tier string)
-- PARTITIONED BY (city)
-- LOCATION 's3://dea-n10-ice-20261218/customers_p/'
-- TBLPROPERTIES ('table_type' = 'ICEBERG');
-- SELECT * FROM "dea_n10"."customers_p$partitions";
-- (Athena cannot change a partition spec later: partition evolution needs Spark on Glue or EMR.)
