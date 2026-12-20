# Unity Catalog governance: hands-on lab (Databricks Free Edition)

Notebook for the video "Unity Catalog Governance: Grants, Row Filters, Column Masks, ABAC and Lineage | Hands-On Lab".
Four parts: grants and revoke, row filters and column masks, a tag-based (ABAC) policy, lineage and audit logs.

## Before you start
1. No shop tables yet? Run `setup_shop_tables.sql` in the SQL editor. It creates `workspace.shop.customers_silver`
   and `workspace.shop.orders_silver` with small sample data.
2. Import `governance_lab.py` (Workspace > Import) and run it on serverless compute.
3. Create an account group `course-analysts` (Settings > Identity and access > Groups) and a service principal
   `course-etl-sp` (Settings > Identity and access > Service principals). In SQL, use the service principal's
   Application ID, not its name: put yours where the Part 1 cell says `<application-id-of-course-etl-sp>`.
4. Create a governed tag `course_pii` (Catalog > Governed tags) for Part 3.

Part 4 also queries `workspace.shop.daily_revenue`. If you don't have that table, that query just returns no rows.
System tables fill in the background, so lineage and audit rows can take a few minutes to appear.

## Exercise solutions
1. `GRANT SELECT ON TABLE workspace.shop_secure.customers TO `course-analysts`;` then
   `SHOW GRANTS ON TABLE workspace.shop_secure.customers;`
2. In `country_filter`, use `country IN ('UK', 'SG')` and run `ALTER TABLE ... SET ROW FILTER` again: non-members see C2 (UK) and C3 (SG).
3. `ALTER TABLE workspace.shop_secure.customers ALTER COLUMN name SET TAGS ('course_pii');` The names are masked as well,
   because the policy matches every column that has the tag.
4. In the lineage graph of `deliveries`, click `address`: it comes from `customers_silver.name`.

## Clean up
The last cell drops the policy and the `shop_secure` schema. The group, service principal and tag stay; delete them in
Settings / Catalog when you no longer need them. Drop `workspace.shop` too if you created it with the setup script.
