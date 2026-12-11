# Hive partitioning vs bucketing

Resources for the FutureX Skills video **"Hive Partitioning vs Bucketing Explained (Hands-On Hadoop Lab)"**.

| File | What it is |
|---|---|
| [`01-load-data.sh`](01-load-data.sh) | Download the 1-million-row customer file and put it into HDFS |
| [`02-partitioning.sql`](02-partitioning.sql) | HiveQL: plain external table, then a table partitioned by country |
| [`03-bucketing.sql`](03-bucketing.sql) | HiveQL: a table bucketed on customer ID into 20 buckets |
| [`04-check-hdfs.sh`](04-check-hdfs.sh) | See the folders (partitions) and files (buckets) Hive created |

## Run it
You need a Hadoop cluster with Hive, for example a Google Cloud Dataproc cluster (see the `dataproc-create-cluster`
folder of this repository). Open an SSH session to the master node, then:

```bash
bash 01-load-data.sh
hive          # paste 02-partitioning.sql, then 03-bucketing.sql (replace YOUR_USER first)
bash 04-check-hdfs.sh
```

Delete the cluster when you're done.

## In short
- **Partitioning**: one folder per value. Use it for columns with few values (country, date); a filter on that
  column reads only the matching folder.
- **Bucketing**: a fixed number of files, chosen by a hash of the column. Use it for columns with many values
  (customer ID): faster lookups, bucketed joins and easy sampling.
- You can combine them: partition by country, then bucket each partition by customer ID.
