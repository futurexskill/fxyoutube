# Amazon Data Firehose: stream JSON to S3 as Parquet, then query it with Athena

Setup sheet and SQL for the FutureX Skills hands-on lab video. Tested in the AWS console in December 2026, Region
US East (N. Virginia) `us-east-1`. Free to use.

## What you build
`demo data (JSON)` → **Amazon Data Firehose** (Direct PUT, record format conversion on) → **S3** (`.parquet` files) → **Athena** (SQL)

Firehose needs a schema to write Parquet: it reads the column names and types from a **Glue Data Catalog table**. Records that
don't fit the table go to an `errors/` prefix instead.

## Cost
A few minutes of demo data is well under 1 GB: the whole lab costs fractions of a cent to a few cents. Nothing is billed per hour,
but **delete everything at the end** (step 6). Set an AWS Budget alarm first if you don't have one.

## Steps
1. **S3**: create a bucket, e.g. `firehose-parquet-lab-<random digits>` (bucket names are global). Defaults: Block all public
   access on, SSE-S3 encryption. Optional tag: `project` = `aws-lab` (makes clean-up easy).
2. **Athena** (query editor): set a query result location, e.g. `s3://<your-bucket>/athena-results/`, then run:
   ```sql
   CREATE DATABASE dea_n1;

   CREATE EXTERNAL TABLE dea_n1.stock_ticks (
     ticker_symbol string,
     sector string,
     change double,
     price double
   )
   STORED AS PARQUET
   LOCATION 's3://<your-bucket>/ticks/'
   TBLPROPERTIES ('project'='aws-lab');
   ```
3. **Firehose**: Create Firehose stream → Source **Direct PUT** → Destination **Amazon S3**.
   - Transform and convert records → **Convert record format: Enabled** → output **Apache Parquet** → Glue: Region us-east-1,
     database `dea_n1`, table `stock_ticks`, version Latest.
   - Destination: your bucket, S3 bucket prefix `ticks/`, error output prefix `errors/`.
   - Buffer hints: size **128 MiB** (64 MiB is the minimum with conversion), interval **60 seconds** (small test data never fills
     the buffer, so the timer decides: about one file a minute). Compression stays off: Parquet output is Snappy-compressed.
   - Service access: let the console create the IAM role. Create the stream and wait for **Active**.
4. **Send data**: on the stream page, Test with demo data → **Start sending demo data** → about 2 minutes → **Stop sending demo
   data** (it keeps sending while the page is open). The demo records look like
   `{"TICKER_SYMBOL":"QXZ","SECTOR":"HEALTHCARE","CHANGE":-0.05,"PRICE":84.51}` (the JSON reader matches column names
   case-insensitively).
5. **Check and query**: S3 → `ticks/` → year/month/day/hour folders → `.parquet` objects. `errors/` should not exist. Then in Athena:
   ```sql
   SELECT sector, count(*) AS n, round(avg(price), 2) AS avg_price
   FROM dea_n1.stock_ticks
   GROUP BY sector
   ORDER BY n DESC;
   ```
   In the video: 25 records in 5 sectors, **0.63 KB scanned** (Parquet reads only the columns the query uses).
6. **Clean up** (in this order):
   ```sql
   DROP TABLE dea_n1.stock_ticks;
   DROP DATABASE dea_n1;
   ```
   - Athena → Query settings → Manage → clear the query result location.
   - Firehose → delete the stream.
   - S3 → **Empty** the bucket, then **Delete** it.
   - IAM → Roles → delete `KinesisFirehoseServiceRole-<stream>-…`; Policies → delete `KinesisFirehoseServicePolicy-<stream>-…`.
   - CloudWatch → Log groups → delete `/aws/kinesisfirehose/<stream>` (created by error logging).
   - Billing → Bills: check nothing unexpected (billing data can lag a few hours).

## Try it yourself
1. Change the output format to **ORC** and compare the file sizes with Parquet.
2. Use **Put record** to send one record with the price as text, and find it under `errors/`.
3. Set a custom S3 prefix with a folder per year and month (see "Custom prefixes" in the Firehose docs) and think about why
   partitions cut Athena cost.
