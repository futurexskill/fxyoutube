-- N8: three changes for CDC to pick up
INSERT INTO public.orders VALUES (201, 'C026', 99.50, 'PLACED');
UPDATE public.orders SET status = 'DELIVERED' WHERE order_id = 1;
DELETE FROM public.orders WHERE order_id = 2;
