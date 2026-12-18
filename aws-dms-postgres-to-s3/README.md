# AWS DMS: PostgreSQL to S3 with change data capture, Parquet and Athena (hands-on lab)

Lab files for the FutureX Skills hands-on video.

## What you build
A small private RDS for PostgreSQL 16 database with an `orders` table (200 rows), copied into an S3 data lake by AWS Database
Migration Service: first a full load, then change data capture (CDC) from the write-ahead log. DMS writes Parquet files; Athena
reads them, and every change row carries an `op` column: `I` insert, `U` update, `D` delete (empty on full-load rows).

- Region: US East (N. Virginia), us-east-1
- Cost: about $0.10 for under an hour. dms.t3.small $0.0372/h (Single-AZ); db.t4g.micro + 20 GB gp3 ≈ $0.02/h; Secrets Manager
  interface endpoint ≈ $0.01/h; S3 gateway endpoint free; S3 + Athena a fraction of a cent. Delete everything at the end.
- Tested in the AWS console in December 2026 (DMS engine 3.5.4, PostgreSQL 16.16-R1).

## Files in this folder
- `seed.sql`: the `orders` table and 200 rows (`generate_series`).
- `dms-user.sql`: a read-only login for DMS with `rds_replication` (password comes from a psql variable, never typed).
- `changes.sql`: one insert, one update, one delete to watch CDC.
- `dms-role-trust.json` + `dms-role-policy.json`: the IAM role DMS uses for the bucket and the secret.
- `source-endpoint-settings.json`, `s3-endpoint-settings.json`, `table-mapping.json`: paste into the DMS forms (JSON editor).
- `athena.sql`: table on the DMS output, the two queries, clean-up.
- `cloudshell-commands.sh`: every shell command, in order, including the full clean-up.

## Steps
**1. Source database**
1. RDS → Parameter groups → Create: `dea-n8-pg`, PostgreSQL, family `postgres16`. Edit → `rds.logical_replication` = `1` → Save.
2. RDS → Create database (full configuration): PostgreSQL 16.x, Dev/Test, single DB instance, `dea-n8-db`, master user `postgres`,
   credentials managed in Secrets Manager, db.t4g.micro, 20 GB gp3 (autoscaling off), default VPC, Public access **No**, default
   security group. Additional configuration: initial database `shop`, parameter group `dea-n8-pg`, automated backups off.

**2. Network, bucket, role, replication instance**
1. VPC → Endpoints: `dea-n8-s3` (S3, **Gateway**, main route table) and a Secrets Manager **Interface** endpoint (subnet in
   us-east-1a, default security group, private DNS on).
2. S3 bucket `dea-n8-dms-<your digits>`.
3. IAM → Create role → Custom trust policy (`dms-role-trust.json`) → inline policy `dea-n8-dms-access` (`dms-role-policy.json`,
   put your bucket name in) → role `dea-n8-dms-role`.
4. DMS → Replication instances → Create: `dea-n8-ri`, dms.t3.small, 20 GB, engine 3.5.4 (3.5.3+ for PostgreSQL 16), single-AZ,
   default VPC, not publicly accessible, us-east-1a, default security group.

**3. Seed and the DMS login**
1. RDS → dea-n8-db → Connect using → CloudShell (a CloudShell VPC environment), blocks 1–3 of `cloudshell-commands.sh`.
2. `SHOW rds.logical_replication;` must say `on`. Run `seed.sql`, then the `dms-user.sql` + `create-secret` block.

**4. Migrate**
1. DMS → Endpoints → source: select RDS instance `dea-n8-db`, Secrets Manager `dea-n8-dms-secret` + role, SSL mode `require`,
   database `shop`, settings `source-endpoint-settings.json`.
2. Target: Amazon S3, bucket + folder `raw`, the role, settings `s3-endpoint-settings.json`. Test both connections (Successful).
3. Database migration task `dea-n8-task`: migrate and replicate, mapping `table-mapping.json`, CloudWatch logs off, premigration
   assessment off, start on create. Wait for "Load completed, replication ongoing": 200 rows, `LOAD00000001.parquet`.
4. Run `changes.sql` (block 4). Within about a minute a timestamped CDC file appears; table statistics show 203.
5. Athena: `athena.sql`. Expect `D 1`, `I 1`, `U 1` and 200 rows with no op.

**5. Clean up (block 5 of `cloudshell-commands.sh`)**
Athena table + database; DMS task, both endpoints, replication instance; RDS instance (skip final snapshot, delete automated
backups); the secret (force); both VPC endpoints; the bucket; the CloudShell VPC environment; then the free leftovers: parameter group,
`dea-n8-dms-role`, and `dms-vpc-role` / `dms-cloudwatch-logs-role` only if this lab created them.

## Try it yourself
1. An Athena view that keeps only the newest version of each `order_id`.
2. Add `"TimestampColumnName": "changed_at"` to the S3 endpoint settings, so every row carries its change time.
3. Add a second table and select both with a wildcard selection rule.
