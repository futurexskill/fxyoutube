-- N8 seed: run inside psql in CloudShell (VPC environment), connected as the master user.
CREATE TABLE public.orders (
  order_id  int PRIMARY KEY,           -- CDC needs a primary key
  customer  varchar(20)   NOT NULL,
  amount    numeric(10,2) NOT NULL,
  status    varchar(12)   NOT NULL
);
INSERT INTO public.orders
SELECT g,
       'C' || lpad((g % 25 + 1)::text, 3, '0'),
       round((10 + random() * 490)::numeric, 2),
       (ARRAY['PLACED','SHIPPED','DELIVERED'])[1 + g % 3]
FROM generate_series(1, 200) AS g;
SELECT count(*) AS orders, sum(amount) AS total FROM public.orders;
SHOW rds.logical_replication;
