-- Replace <your-digits> with the digits of your bucket name. Run one statement at a time.

CREATE TABLE products (product_id int, name varchar(50), category varchar(20));

COPY products FROM 's3://dea-n6-rs-<your-digits>/products/' IAM_ROLE default FORMAT CSV IGNOREHEADER 1;

SELECT count(*) FROM products;

CREATE EXTERNAL SCHEMA s3data FROM DATA CATALOG DATABASE 'dea_n6' IAM_ROLE default;

SELECT count(*) FROM s3data.sales_ext;

SELECT p.category, round(sum(s.amount), 2) AS revenue
FROM s3data.sales_ext s JOIN products p ON p.product_id = s.product_id
GROUP BY 1 ORDER BY 2 DESC;

-- What did it cost? (0.375 = the US East (N. Virginia) price per RPU-hour shown on the pricing page)
SELECT sum(charged_seconds) AS charged_rpu_seconds,
       round(sum(charged_seconds) / 3600.0 * 0.375, 4) AS est_usd
FROM sys_serverless_usage;

-- Before clean-up: removes only the link in Redshift (the Glue database is dropped in Athena)
DROP SCHEMA s3data;
