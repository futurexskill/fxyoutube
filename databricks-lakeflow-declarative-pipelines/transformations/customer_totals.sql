-- Gold, in SQL: total spend per customer. LEFT JOIN keeps orders with no customer as "Unknown".
CREATE OR REFRESH MATERIALIZED VIEW customer_totals
COMMENT "Total spend per customer"
AS SELECT
  coalesce(c.name, 'Unknown') AS customer,
  sum(o.amount)               AS total_spend,
  count(*)                    AS orders
FROM orders_silver o
LEFT JOIN customers_silver c ON o.customer_id = c.customer_id
GROUP BY coalesce(c.name, 'Unknown');
