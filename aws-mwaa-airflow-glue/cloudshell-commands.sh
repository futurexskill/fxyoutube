# N9 CloudShell commands (us-east-1), as run on camera 2026-12-18. Paste one block at a time.
# Everything the lab makes is tagged project=aws-de-labs where the API allows it.
# 1) bucket for DAGs, scripts and data: versioning ON (MWAA needs it), public access blocked (the default)
B=dea-n9-airflow-$(date +%s | tail -c 6); echo $B
aws s3api create-bucket --bucket $B --query Location --output text
aws s3api put-bucket-versioning --bucket $B --versioning-configuration Status=Enabled
aws s3api put-bucket-tagging --bucket $B --tagging 'TagSet=[{Key=project,Value=aws-de-labs}]'
aws s3api get-bucket-versioning --bucket $B --output text
aws s3api get-public-access-block --bucket $B --query PublicAccessBlockConfiguration --output text

# 2) the three lab files (create them with nano or a heredoc: contents are in this folder) -> S3
aws s3 cp orders.csv s3://$B/data/orders.csv
aws s3 cp clean_orders.py s3://$B/scripts/clean_orders.py
aws s3 cp run_glue_clean.py s3://$B/dags/run_glue_clean.py

# 3) Glue role (bucket-only S3 access) + Python shell job, then one manual run
aws iam create-role --role-name dea-n9-glue-role --tags Key=project,Value=aws-de-labs --query Role.RoleName --output text \
  --assume-role-policy-document file://glue-trust.json
aws iam attach-role-policy --role-name dea-n9-glue-role --policy-arn arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole
aws iam put-role-policy --role-name dea-n9-glue-role --policy-name dea-n9-bucket --policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:GetObject","s3:PutObject"],"Resource":"arn:aws:s3:::'$B'/*"}]}'
sleep 10
aws glue create-job --name dea-n9-clean --role dea-n9-glue-role --max-capacity 0.0625 --tags project=aws-de-labs \
  --command Name=pythonshell,PythonVersion=3.9,ScriptLocation=s3://$B/scripts/clean_orders.py \
  --default-arguments "{\"--bucket\":\"$B\"}" --query Name --output text
RUN=$(aws glue start-job-run --job-name dea-n9-clean --query JobRunId --output text); while :; do
  ST=$(aws glue get-job-run --job-name dea-n9-clean --run-id $RUN --query JobRun.JobRunState --output text); echo "$(date +%T) $ST"
  [[ $ST =~ ^(SUCCEEDED|FAILED|ERROR|STOPPED|TIMEOUT)$ ]] && break; sleep 15; done
aws s3 cp s3://$B/out/orders_clean.csv -
aws s3 rm s3://$B/out/orders_clean.csv      # let the Airflow run write it again

# 4) MWAA does not support use1-az3: which AZ name is it in your account? (the MWAA VPC template uses the first two AZs)
aws ec2 describe-availability-zones --query "AvailabilityZones[].[ZoneName,ZoneId]" --output text

# --- console: MWAA > Create environment (dea-n9-env, Airflow 3.3.1, bucket + dags), Create MWAA VPC (stack dea-n9-vpc,
#     EnvironmentName dea-n9), VPC dea-n9-vpc, Public network, mw1.micro, task logs INFO, Create a new role > Create environment

# 5) right after Create environment: let the MWAA execution role run the Glue job
ROLE=$(aws mwaa get-environment --name dea-n9-env --query Environment.ExecutionRoleArn --output text); ROLE=${ROLE##*/}; echo $ROLE
aws iam put-role-policy --role-name $ROLE --policy-name dea-n9-run-glue --policy-document file://mwaa-glue-policy.json
aws iam get-role-policy --role-name $ROLE --policy-name dea-n9-run-glue --query PolicyDocument.Statement --output json

# --- Airflow UI: Dags > dea_n9_glue_clean > unpause > Trigger > Single Run; follow the task log
# 6) the run from the AWS side
aws glue get-job-runs --job-name dea-n9-clean --query 'JobRuns[].[StartedOn,JobRunState,ExecutionTime]' --output text
aws s3 cp s3://$B/out/orders_clean.csv -

# 7) clean-up, same sitting. Console: MWAA > dea-n9-env > Delete (20-30 min). Meanwhile:
aws glue delete-job --job-name dea-n9-clean --output text
aws iam detach-role-policy --role-name dea-n9-glue-role --policy-arn arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole
aws iam delete-role-policy --role-name dea-n9-glue-role --policy-name dea-n9-bucket
aws iam delete-role --role-name dea-n9-glue-role
while ST=$(aws mwaa get-environment --name dea-n9-env --query Environment.Status --output text 2>/dev/null); do echo "$(date +%T) $ST"; sleep 60; done
# the security group MWAA created is not part of the stack: delete it first, or the VPC can't be deleted
VPC=$(aws cloudformation describe-stack-resources --stack-name dea-n9-vpc --logical-resource-id VPC --query 'StackResources[0].PhysicalResourceId' --output text)
SG=$(aws ec2 describe-security-groups --filters Name=vpc-id,Values=$VPC Name=group-name,Values='airflow-security-group-dea-n9-env-*' --query 'SecurityGroups[0].GroupId' --output text)
aws ec2 delete-security-group --group-id $SG
aws cloudformation delete-stack --stack-name dea-n9-vpc
R=$ROLE
P=$(aws iam list-attached-role-policies --role-name $R --query 'AttachedPolicies[0].PolicyArn' --output text)
aws iam detach-role-policy --role-name $R --policy-arn $P && aws iam delete-policy --policy-arn $P
aws iam delete-role-policy --role-name $R --policy-name dea-n9-run-glue
aws iam delete-role --role-name $R
for G in $(aws logs describe-log-groups --log-group-name-prefix airflow-dea-n9-env --query 'logGroups[].logGroupName' --output text); do aws logs delete-log-group --log-group-name $G; done
aws s3api delete-objects --bucket $B --delete "$(aws s3api list-object-versions --bucket $B --query '{Objects: [Versions,DeleteMarkers][][].{Key:Key,VersionId:VersionId}}' --output json)"
aws s3 rb s3://$B
aws cloudformation wait stack-delete-complete --stack-name dea-n9-vpc && echo stack deleted
# 8) nothing left?
aws mwaa list-environments --query 'length(Environments)'
aws ec2 describe-nat-gateways --filter Name=state,Values=pending,available,deleting --query 'length(NatGateways)'
aws ec2 describe-addresses --query 'length(Addresses)'
