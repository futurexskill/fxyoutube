-- N8 Athena: replace the bucket name with yours
CREATE DATABASE IF NOT EXISTS dea_n8;

CREATE EXTERNAL TABLE dea_n8.orders_raw (
  op       string,          -- I / U / D on CDC rows; empty on full-load rows
  order_id int,
  customer string,
  amount   decimal(10,2),
  status   string
)
STORED AS PARQUET
LOCATION 's3://dea-n8-dms-<digits>/raw/public/orders/';

SELECT op, count(*) AS rows FROM dea_n8.orders_raw GROUP BY op ORDER BY op;

SELECT "$path" AS file, * FROM dea_n8.orders_raw WHERE op IS NOT NULL;

-- clean-up
DROP TABLE dea_n8.orders_raw;
DROP DATABASE dea_n8;
