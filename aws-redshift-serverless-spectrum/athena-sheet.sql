-- Replace <your-digits> with the digits of your bucket name. Run one statement at a time.

CREATE DATABASE dea_n6;

CREATE EXTERNAL TABLE dea_n6.sales_ext (
  sale_id int, sale_date string, product_id int, quantity int, amount double)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ','
LOCATION 's3://dea-n6-rs-<your-digits>/sales/'
TBLPROPERTIES ('skip.header.line.count'='1', 'project'='aws-de-labs');

SELECT count(*) FROM dea_n6.sales_ext;

-- Clean-up (after the Redshift part)
DROP TABLE dea_n6.sales_ext;
DROP DATABASE dea_n6;
