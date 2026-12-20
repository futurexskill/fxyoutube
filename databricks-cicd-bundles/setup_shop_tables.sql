-- Run once before governance_lab.py if your workspace has no workspace.shop tables yet.
-- Small sample data: the same four customers as in the video; order rows are a sample.
CREATE SCHEMA IF NOT EXISTS workspace.shop;

CREATE OR REPLACE TABLE workspace.shop.customers_silver (customer_id STRING, name STRING, country STRING);
INSERT INTO workspace.shop.customers_silver VALUES
  ('C1', 'Asha', 'IN'), ('C2', 'Ben', 'UK'), ('C3', 'Chen', 'SG'), ('C4', 'Dara', 'US');

CREATE OR REPLACE TABLE workspace.shop.orders_silver (order_id INT, customer_id STRING, order_date DATE, amount DOUBLE);
INSERT INTO workspace.shop.orders_silver VALUES
  (1, 'C1', DATE'2026-12-01', 120.0), (2, 'C2', DATE'2026-12-01', 75.5), (3, 'C3', DATE'2026-12-02', 210.0),
  (4, 'C1', DATE'2026-12-02', 42.0),  (5, 'C4', DATE'2026-12-03', 99.9);
