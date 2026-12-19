# Athena + Apache Iceberg: update, delete, merge, time travel

## What you build
An Apache Iceberg table on S3, created and changed with Amazon Athena SQL: ten customers inserted, then a row-level UPDATE,
DELETE and MERGE (upsert). You look at the snapshots each commit makes, read the table as it was with `FOR VERSION AS OF`
and `FOR TIMESTAMP AS OF`, add a column without rewriting data, and compact the small files with `OPTIMIZE`.

- Region: US East (N. Virginia), us-east-1. Athena engine version 3 (the primary workgroup default).
- Cost: under a cent. Athena charges $5 per TB scanned with a 10 MB minimum per query (~20 queries ≈ $0.001);
  CREATE / ALTER / DROP statements are free; S3 holds a few KB. **Delete everything at the end.**
- Tested in December 2026.

## Files
- `iceberg-sheet.sql`: every statement in order (Q01–Q20), plus a try-it. Run one statement at a time.
  Replace `dea-n10-ice-20261218` with your own bucket name.

## Steps
1. **Table** – S3: create a bucket `dea-n10-ice-<date or digits>` with the defaults. Athena → Query settings → Manage:
   result location `s3://<bucket>/athena-results/` (note your old value first). Q01 `CREATE DATABASE dea_n10`, Q02 the Iceberg
   table (`TBLPROPERTIES ('table_type'='ICEBERG')`, `LOCATION 's3://<bucket>/customers/'`), Q03 INSERT 10 rows, Q04 SELECT.
   In S3, `customers/` now has `data/` (one Parquet file) and `metadata/` (metadata.json files, a manifest, a manifest list).
2. **Change** – Q05 UPDATE, Q06 DELETE, Q07 MERGE, Q08 SELECT. Q10 `"customers$snapshots"`: one append + three overwrites.
   Q11 `FOR VERSION AS OF <first snapshot_id>` and Q12 `FOR TIMESTAMP AS OF (current_timestamp - interval '4' minute)`
   (pick a time between your INSERT and your UPDATE): the original 10 rows. Q13 ADD COLUMNS email, Q14 old rows read NULL.
   Q15 `"customers$files"`: 3 data files. Q16 set `optimize_rewrite_data_file_threshold` to 1 (default 5), Q17 OPTIMIZE …
   BIN_PACK, Q18: 1 data file.
3. **Clean-up** – Q19 `DROP TABLE` (for Iceberg this also deletes the table's data in S3), Q20 `DROP DATABASE`. Set the Athena
   result location back to the value you had before. Empty the bucket, delete it, and check the Glue Data Catalog: no `dea_n10`.

## Try it yourself
- Create a second table `PARTITIONED BY (city)`, insert the rows, and query `"customers_p$partitions"`.
  (Athena can't change a partition spec later: partition evolution needs Spark on Glue or EMR.)
- Query `"customers$history"` and compare it with `"customers$snapshots"`.
