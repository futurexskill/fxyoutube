# Databricks notebook source
# MAGIC %md
# MAGIC # Unity Catalog governance lab
# MAGIC Who can see what: grants, row filters, column masks, tag-based policies, lineage and audit.
# MAGIC
# MAGIC Runs on Databricks Free Edition (serverless). Uses the `workspace.shop` tables (no shop tables yet? run
# MAGIC `setup_shop_tables.sql` first) and creates its own copies in a new schema, `workspace.shop_secure`.
# MAGIC
# MAGIC Before you start: create a group **course-analysts** and a service principal **course-etl-sp**
# MAGIC (Settings > Identity and access). Copy the service principal's **application ID**: SQL names a
# MAGIC service principal by that ID, not by its display name.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Setup: the secure copies

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.shop_secure;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.shop_secure.customers AS
# MAGIC SELECT customer_id, name, country,
# MAGIC        concat(lower(name), '@example.com') AS email,
# MAGIC        concat('+1-555-01', right(customer_id, 1), '0') AS phone
# MAGIC FROM workspace.shop.customers_silver;
# MAGIC
# MAGIC CREATE OR REPLACE TABLE workspace.shop_secure.orders AS
# MAGIC SELECT order_id, customer_id, order_date, amount FROM workspace.shop.orders_silver;
# MAGIC
# MAGIC SELECT * FROM workspace.shop_secure.customers ORDER BY customer_id;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 1: GRANT and REVOKE
# MAGIC To read a table, a principal needs three privileges: USE CATALOG on the catalog, USE SCHEMA on the schema,
# MAGIC and SELECT on the table (or on the schema, which the tables inherit).

# COMMAND ----------

# MAGIC %sql
# MAGIC GRANT USE CATALOG ON CATALOG workspace TO `course-analysts`;
# MAGIC GRANT USE SCHEMA ON SCHEMA workspace.shop_secure TO `course-analysts`;
# MAGIC GRANT SELECT ON TABLE workspace.shop_secure.orders TO `course-analysts`;
# MAGIC SHOW GRANTS `course-analysts` ON TABLE workspace.shop_secure.orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- A grant on the schema is inherited by every table in it, today's and tomorrow's.
# MAGIC GRANT SELECT ON SCHEMA workspace.shop_secure TO `course-analysts`;
# MAGIC SHOW GRANTS `course-analysts` ON SCHEMA workspace.shop_secure;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- The ETL service principal writes the tables. Replace the ID with your service principal's application ID.
# MAGIC GRANT USE CATALOG ON CATALOG workspace TO `<application-id-of-course-etl-sp>`;
# MAGIC GRANT USE SCHEMA, SELECT, MODIFY ON SCHEMA workspace.shop_secure TO `<application-id-of-course-etl-sp>`;
# MAGIC SHOW GRANTS ON SCHEMA workspace.shop_secure;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- REVOKE takes a privilege away again. There is no DENY: access is simply the absence of a grant.
# MAGIC REVOKE SELECT ON TABLE workspace.shop_secure.orders FROM `course-analysts`;
# MAGIC SHOW GRANTS `course-analysts` ON TABLE workspace.shop_secure.orders;

# COMMAND ----------

# MAGIC %sql
# MAGIC DENY SELECT ON TABLE workspace.shop_secure.orders TO `course-analysts`;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Ownership: the owner can do everything on the object, including granting. Hand a table over to the group.
# MAGIC CREATE OR REPLACE TABLE workspace.shop_secure.region_targets AS
# MAGIC SELECT * FROM VALUES ('IN', 500), ('UK', 300), ('SG', 200), ('US', 400) AS v(country, target);
# MAGIC ALTER TABLE workspace.shop_secure.region_targets OWNER TO `course-analysts`;
# MAGIC SELECT table_name, table_owner FROM system.information_schema.tables
# MAGIC WHERE table_schema = 'shop_secure' AND table_name = 'region_targets';

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 2: row filters and column masks
# MAGIC A row filter is a SQL function that returns true for the rows a user may see. A column mask is a SQL function
# MAGIC that returns the value a user sees in place of the real one. Both run on every query, for everyone.

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Members of course-analysts see every country. Everyone else, including us right now, sees only the UK.
# MAGIC CREATE OR REPLACE FUNCTION workspace.shop_secure.country_filter(country STRING)
# MAGIC RETURN IF(is_account_group_member('course-analysts'), TRUE, country = 'UK');
# MAGIC
# MAGIC ALTER TABLE workspace.shop_secure.customers SET ROW FILTER workspace.shop_secure.country_filter ON (country);
# MAGIC SELECT * FROM workspace.shop_secure.customers ORDER BY customer_id;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Only course-analysts see the real e-mail. Everyone else sees the domain only.
# MAGIC CREATE OR REPLACE FUNCTION workspace.shop_secure.mask_email(email STRING)
# MAGIC RETURN IF(is_account_group_member('course-analysts'), email, concat('***@', substring_index(email, '@', -1)));
# MAGIC
# MAGIC ALTER TABLE workspace.shop_secure.customers ALTER COLUMN email SET MASK workspace.shop_secure.mask_email;
# MAGIC ALTER TABLE workspace.shop_secure.customers DROP ROW FILTER;
# MAGIC SELECT * FROM workspace.shop_secure.customers ORDER BY customer_id;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- The older way: a dynamic view. It works, but only for people who query the view, not the table.
# MAGIC CREATE OR REPLACE VIEW workspace.shop_secure.customers_uk AS
# MAGIC SELECT customer_id, name, country, email FROM workspace.shop_secure.customers
# MAGIC WHERE is_account_group_member('course-analysts') OR country = 'UK';
# MAGIC SELECT * FROM workspace.shop_secure.customers_uk;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Remove the mask again (the next part masks e-mails with a tag instead).
# MAGIC ALTER TABLE workspace.shop_secure.customers ALTER COLUMN email DROP MASK;
# MAGIC DROP VIEW workspace.shop_secure.customers_uk;
# MAGIC SELECT * FROM workspace.shop_secure.customers ORDER BY customer_id;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 3: tag-based policies (ABAC)
# MAGIC Tag the sensitive columns once, then write one policy for the whole schema. The tag must be a **governed tag**
# MAGIC (Catalog > Governed tags): here `course_pii`.

# COMMAND ----------

# MAGIC %sql
# MAGIC ALTER TABLE workspace.shop_secure.customers ALTER COLUMN email SET TAGS ('course_pii');
# MAGIC ALTER TABLE workspace.shop_secure.customers ALTER COLUMN phone SET TAGS ('course_pii');
# MAGIC
# MAGIC CREATE OR REPLACE FUNCTION workspace.shop_secure.mask_pii(v STRING) RETURN '***';
# MAGIC
# MAGIC CREATE POLICY mask_course_pii ON SCHEMA workspace.shop_secure
# MAGIC COLUMN MASK workspace.shop_secure.mask_pii
# MAGIC TO `account users` EXCEPT `course-analysts`
# MAGIC FOR TABLES
# MAGIC MATCH COLUMNS has_tag('course_pii') AS c
# MAGIC ON COLUMN c;
# MAGIC
# MAGIC SELECT * FROM workspace.shop_secure.customers ORDER BY customer_id;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- A new column with the tag is masked automatically: no new policy needed.
# MAGIC CREATE OR REPLACE TABLE workspace.shop_secure.deliveries AS
# MAGIC SELECT o.order_id, c.name, concat(c.name, ' Street 1') AS address
# MAGIC FROM workspace.shop_secure.orders o JOIN workspace.shop.customers_silver c ON o.customer_id = c.customer_id;
# MAGIC ALTER TABLE workspace.shop_secure.deliveries ALTER COLUMN address SET TAGS ('course_pii');
# MAGIC SELECT * FROM workspace.shop_secure.deliveries ORDER BY order_id LIMIT 5;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Part 4: lineage and audit
# MAGIC Unity Catalog records which tables and columns each query reads and writes, and who did what.
# MAGIC Open the `deliveries` table in Catalog Explorer > Lineage, then query the system tables.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT source_table_full_name, target_table_full_name, entity_type, max(event_time) AS last_seen
# MAGIC FROM system.access.table_lineage
# MAGIC WHERE target_table_full_name LIKE 'workspace.shop%'
# MAGIC GROUP BY ALL ORDER BY target_table_full_name;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT source_table_name, source_column_name, target_table_name, target_column_name
# MAGIC FROM system.access.column_lineage
# MAGIC WHERE target_table_full_name IN ('workspace.shop_secure.deliveries', 'workspace.shop.daily_revenue')
# MAGIC GROUP BY ALL ORDER BY target_column_name;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Who changed permissions today? (The audit log can lag by a few minutes.)
# MAGIC SELECT event_time, action_name, request_params.securable_full_name AS object
# MAGIC FROM system.access.audit
# MAGIC WHERE service_name = 'unityCatalog' AND action_name IN ('updatePermissions', 'createPolicy', 'updateTables')
# MAGIC   AND event_date = current_date()
# MAGIC ORDER BY event_time DESC LIMIT 10;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Clean up
# MAGIC Drops everything this lab created. Keep the group, service principal and governed tag if you want to try again.

# COMMAND ----------

# MAGIC %sql
# MAGIC DROP POLICY mask_course_pii ON SCHEMA workspace.shop_secure;
# MAGIC DROP SCHEMA IF EXISTS workspace.shop_secure CASCADE;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Exercises
# MAGIC 1. Grant `course-analysts` SELECT on `customers` only, then check it with SHOW GRANTS.
# MAGIC 2. Change the row filter so everyone outside `course-analysts` sees the UK **and** Singapore.
# MAGIC 3. Tag `customers.name` with `course_pii` and query the table: what happens, and why?
