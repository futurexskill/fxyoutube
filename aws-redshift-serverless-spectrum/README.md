# Amazon Redshift Serverless: load with COPY and query S3 with Spectrum

Data files, policies and SQL for the FutureX Skills hands-on lab video. Tested in the AWS console in December 2026, Region
US East (N. Virginia) `us-east-1`. Free to use.

## What you build
A small Redshift Serverless warehouse (namespace + 4-RPU workgroup) with a daily usage limit as a safety net. You load a products
file into a Redshift table with COPY, read sales files in place in S3 with Redshift Spectrum (through a Glue Data Catalog table made
with Athena), and join both in one query. A last query shows what you spent.

- Region: US East (N. Virginia), us-east-1
- Cost: about ten cents. Redshift Serverless is $0.375 per RPU-hour in this Region, per second with a 60-second minimum; 4 RPUs =
  $1.50 per hour while queries run. The video measured 720 RPU-seconds (about 7.5 cents). Athena and S3: less than a tenth of a cent.
  First-time Serverless accounts may get a free-trial credit; don't count on it.

## Files in this folder
- `data/products/products.csv`: 20 products (id, name, category), uploaded to `products/` in step 1
- `data/sales/sales-part-0.csv` to `sales-part-3.csv`: 2,000 sales in four files of similar size, uploaded to `sales/` in step 1
- `athena-sheet.sql`: Athena database + `sales_ext` external table + count (step 2), DROP statements (clean-up)
- `trust-policy.json`: custom trust policy for the Redshift role: redshift + redshift-serverless may assume it (step 3)
- `role-policy.json`: inline policy: read the lab bucket + read the Glue catalog (step 3)
- `redshift-sheet.sql`: Query editor v2 SQL: CREATE TABLE, COPY, external schema, Spectrum count, the join, the cost query,
  DROP SCHEMA (steps 6-7)

Replace `<your-digits>` in the `.sql` files and `role-policy.json` with the digits of your bucket name.

## Steps
**1. Bucket and data**
1. S3 → Create bucket → General purpose, name `dea-n6-rs-<your-digits>`. Versioning off, tag `project` = `aws-lab`,
   S3 managed keys → Create.
2. Create folders `products` and `sales`.
3. Upload `products.csv` to `products/`, and the four `sales-part-*.csv` files to `sales/` (54.8 KB in total).

**2. Glue table with Athena**
1. Athena → Query settings → Manage → result location `s3://dea-n6-rs-<your-digits>/athena-results/` → Save.
2. From `athena-sheet.sql`: `CREATE DATABASE dea_n6;`, then `CREATE EXTERNAL TABLE dea_n6.sales_ext ...`.
3. `SELECT count(*) FROM dea_n6.sales_ext;` → 2000.

**3. IAM role for Redshift**
(The namespace form has a "Create IAM role" button; in the video it failed, so the role is made in IAM. That also lets you trust
both Redshift services.)
1. IAM → Roles → Create role → **Custom trust policy** → paste `trust-policy.json` → Next.
2. Skip managed policies (they allow far more than needed) → create the role, then add an **inline policy** from `role-policy.json`.
3. Role name `dea-n6-redshift-role`, description "Redshift Serverless reads the lab bucket and the Glue catalog", tag `project` → Create role.

**4. Namespace and workgroup**
1. Amazon Redshift → Serverless → **Custom configuration** → Get started → **Customize settings**.
2. Namespace `dea-n6-ns`, database `dev`. Admin user credentials: leave **Customize** unticked (you log in with IAM, so no password
   and no Secrets Manager secret, which would cost $0.40 a month).
3. Permissions → Associate IAM roles → tick `dea-n6-redshift-role` → Associate. (If it's not listed, reload the page and fill in the
   form again.) Select it → Set default → **Make default**, so SQL can say `IAM_ROLE default`.
4. Audit logging: off.
5. Workgroup `dea-n6-wg`. Base capacity: change the default **128** RPUs to **4** (the smallest; 128 would be about $48 an hour).
6. Network: default VPC, security group and subnets; not publicly accessible. Autonomics: Don't use extra compute.
7. Save configuration. Wait a few minutes until the workgroup is **Available**.

**5. Usage limit (safety net)**
1. Workgroup `dea-n6-wg` → Limits → Manage usage limits → Add limit.
2. Frequency **Daily**, usage limit **1 RPU-hour**, action **Turn off user queries** → Save changes.
   The workgroup can't spend more than 1 RPU-hour (37.5 cents) a day.

**6. Query editor v2: COPY and Spectrum**
1. Query data → Query in query editor v2 → click `dea-n6-wg` → **Federated user**, database `dev` → Create connection.
2. From `redshift-sheet.sql`: `CREATE TABLE products ...` (billing starts with the first statement).
3. `COPY products FROM 's3://.../products/' IAM_ROLE default FORMAT CSV IGNOREHEADER 1;` → 20 records loaded.
4. `CREATE EXTERNAL SCHEMA s3data FROM DATA CATALOG DATABASE 'dea_n6' IAM_ROLE default;`
5. `SELECT count(*) FROM s3data.sales_ext;` → 2000 rows read from S3 by Spectrum (included in RPU-hours on Serverless).
6. The join: revenue per category from S3 sales + the Redshift products table → 5 rows, electronics first.

**7. What did it cost?**
1. Run the `sys_serverless_usage` query from `redshift-sheet.sql`: charged RPU-seconds and an estimate in dollars.
2. Run `DROP SCHEMA s3data;` (removes only the link in Redshift; the Glue database is dropped in Athena).

## Clean-up checklist
- [ ] Redshift Serverless → workgroup `dea-n6-wg` (refresh until Available) → Actions → Delete workgroup → tick "Delete the associated
      namespace" → **untick Create final snapshot** (a kept snapshot bills every month) → type `delete` → Delete
- [ ] Athena: `DROP TABLE dea_n6.sales_ext;` then `DROP DATABASE dea_n6;`
- [ ] Athena: Query settings → Manage → clear the result location → Save
- [ ] S3: empty and delete `dea-n6-rs-<your-digits>`
- [ ] Redshift Serverless → Namespaces: if `dea-n6-ns` is still there, delete it (final snapshot unticked). If you get a conflict
      ("operation running"), wait a minute and try again
- [ ] IAM → Roles: delete `dea-n6-redshift-role`
- [ ] Secrets Manager: no admin secret left (there should be none if you didn't customize admin credentials)
- [ ] Redshift → Snapshots: none left from this lab

## Try it yourself
1. Use `UNLOAD` to write the join result back to S3 as Parquet (the role needs write access to that S3 prefix).
2. Add a second usage limit: weekly, with the action Alert.
3. COPY the sales files into Redshift too, and compare the query time with Spectrum.

## Exam tips
- Spiky or unpredictable analytics with no cluster to manage → Redshift Serverless; steady 24x7 heavy load → provisioned RA3 (reserved pricing).
- Query S3 data from Redshift without loading it → Spectrum (external schema over the Glue Data Catalog).
- Share live Redshift data with another team or account without copying → data sharing.
- Fast loads → COPY from many files of similar size, compressed or columnar.
