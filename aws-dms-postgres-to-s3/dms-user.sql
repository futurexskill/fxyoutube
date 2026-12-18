-- N8: a login just for DMS (password comes from the psql variable :pw, generated in CloudShell, never shown)
CREATE USER dms_user PASSWORD :'pw';
GRANT rds_replication TO dms_user;            -- may create a logical replication slot (CDC)
GRANT USAGE ON SCHEMA public TO dms_user;
GRANT SELECT ON public.orders TO dms_user;    -- read only, one table
