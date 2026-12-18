# N8 CloudShell commands, as run on camera 2026-12-18. Blocks 1-4: the VPC environment dea-n8-vpc (RDS > dea-n8-db >
# Connect using > CloudShell > Launch CloudShell). Block 5: the normal us-east-1 CloudShell (the VPC one has no route to
# the DMS / RDS / IAM APIs). Paste one block at a time. No password is ever typed or printed.
# 1) connect as the master user: password read from the RDS-managed secret
export PGHOST="<your dea-n8-db endpoint>"      # RDS > dea-n8-db > Connectivity & security > Endpoint
export PGUSER=postgres PGDATABASE=shop PGSSLMODE=verify-full PGSSLROOTCERT=/certs/global-bundle.pem
SECRET=$(aws secretsmanager list-secrets --filters Key=name,Values='rds!db' --query 'SecretList[0].Name' --output text)
export PGPASSWORD=$(aws secretsmanager get-secret-value --secret-id "$SECRET" --query SecretString --output text | jq -r .password)
psql -c 'select version();'

# 2) seed the table (paste seed.sql into psql, or run it from a heredoc)
psql <<'SQL'
-- contents of seed.sql
SQL

# 3) a DMS login with a random password, stored straight into its own secret
DMS_PW=$(openssl rand -hex 16)
psql -v pw="$DMS_PW" <<'SQL'
-- contents of dms-user.sql
SQL
aws secretsmanager create-secret --name dea-n8-dms-secret --tags Key=project,Value=aws-de-labs \
  --secret-string "$(jq -n --arg h "$PGHOST" --arg p "$DMS_PW" '{username:"dms_user",password:$p,host:$h,port:5432,engine:"postgres",dbname:"shop"}')" \
  --query Name --output text
unset DMS_PW

# 4) three changes for CDC (= changes.sql), then a count: still 200 rows (one in, one out)
psql <<'SQL'
INSERT INTO public.orders VALUES (201, 'C026', 99.50, 'PLACED');
UPDATE public.orders SET status = 'DELIVERED' WHERE order_id = 1;
DELETE FROM public.orders WHERE order_id = 2;
SELECT count(*) AS orders FROM public.orders;
SQL

# 5) clean-up (us-east-1 CloudShell). Athena first: DROP TABLE dea_n8.orders_raw; DROP DATABASE dea_n8;
TASK=$(aws dms describe-replication-tasks --filters Name=replication-task-id,Values=dea-n8-task --query 'ReplicationTasks[0].ReplicationTaskArn' --output text)
aws dms stop-replication-task --replication-task-arn $TASK --query ReplicationTask.Status --output text
aws dms wait replication-task-stopped --filters Name=replication-task-arn,Values=$TASK && aws dms delete-replication-task --replication-task-arn $TASK --query ReplicationTask.Status --output text
aws rds delete-db-instance --db-instance-identifier dea-n8-db --skip-final-snapshot --delete-automated-backups --query DBInstance.DBInstanceStatus --output text
aws dms wait replication-task-deleted --filters Name=replication-task-arn,Values=$TASK
for E in dea-n8-db dea-n8-s3-target; do
  aws dms delete-endpoint --endpoint-arn $(aws dms describe-endpoints --filters Name=endpoint-id,Values=$E --query 'Endpoints[0].EndpointArn' --output text) --query Endpoint.Status --output text
done
RI=$(aws dms describe-replication-instances --filters Name=replication-instance-id,Values=dea-n8-ri --query 'ReplicationInstances[0].ReplicationInstanceArn' --output text)
aws dms delete-replication-instance --replication-instance-arn $RI --query ReplicationInstance.ReplicationInstanceStatus --output text
aws secretsmanager delete-secret --secret-id dea-n8-dms-secret --force-delete-without-recovery --query Name --output text
aws ec2 delete-vpc-endpoints --vpc-endpoint-ids "<your S3 gateway vpce-id>" "<your Secrets Manager vpce-id>" --query Unsuccessful --output text
aws s3 rm "s3://dea-n8-dms-<digits>" --recursive && aws s3 rb "s3://dea-n8-dms-<digits>"
aws rds wait db-instance-deleted --db-instance-identifier dea-n8-db && echo rds-deleted
aws dms wait replication-instance-deleted --filters Name=replication-instance-arn,Values=$RI && echo ri-deleted
aws rds delete-db-parameter-group --db-parameter-group-name dea-n8-pg && echo pg-deleted
aws iam delete-role-policy --role-name dea-n8-dms-role --policy-name dea-n8-dms-access && aws iam delete-role --role-name dea-n8-dms-role
# dms-vpc-role + dms-cloudwatch-logs-role: delete ONLY if this lab created them (DMS makes them on first use; other DMS work needs them)
for R in dms-vpc-role dms-cloudwatch-logs-role; do
  for P in $(aws iam list-attached-role-policies --role-name $R --query 'AttachedPolicies[].PolicyArn' --output text); do
    aws iam detach-role-policy --role-name $R --policy-arn $P; done
  aws iam delete-role --role-name $R
done
# then delete the CloudShell VPC environment: CloudShell > dea-n8-vpc tab > Actions > Delete
