-- Target table. Run in the store_orders database as your lab user.
CREATE TABLE IF NOT EXISTS store_orders (
    order_id  INTEGER       PRIMARY KEY,
    order_ts  TIMESTAMP     NOT NULL,
    store     VARCHAR(50)   NOT NULL,
    country   CHAR(2)       NOT NULL,
    product   VARCHAR(100)  NOT NULL,
    qty       INTEGER       NOT NULL,
    price     NUMERIC(10,2) NOT NULL
);
