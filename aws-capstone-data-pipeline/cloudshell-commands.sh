# Event-driven pipeline CloudShell commands (us-east-1), as run on camera 2026-12-19. Paste one block at a time.
# Put the six lab files (day1.csv, day2.csv, day3-bad.csv, etl_job.py, pipeline.asl.json, sfn-policy.json) in ~/n12 first
# (CloudShell: Actions > Upload file, or paste them with heredocs). Everything is tagged project=aws-de-labs.

# 1) bucket + send its events to EventBridge (can take ~5 minutes to start working)
mkdir -p ~/n12 && cd ~/n12
B=dea-n12-pipe-$(date +%s | tail -c 6); echo "B=$B" > ~/n12/env.sh; echo $B
aws s3api create-bucket --bucket $B --query Location --output text
aws s3api put-bucket-tagging --bucket $B --tagging 'TagSet=[{Key=project,Value=aws-de-labs}]'
aws s3api put-bucket-notification-configuration --bucket $B --notification-configuration '{"EventBridgeConfiguration":{}}'
aws s3api get-bucket-notification-configuration --bucket $B

# 2) upload the Glue script and the first file; Glue role; the Glue Spark job (Glue 6.0, 2 x G.1X = 2 DPU, 10-minute timeout)
aws s3 cp etl_job.py s3://$B/scripts/etl_job.py
aws s3 cp day1.csv s3://$B/raw/day1.csv
aws iam create-role --role-name dea-n12-glue-role --tags Key=project,Value=aws-de-labs --query Role.RoleName --output text \
  --assume-role-policy-document '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"glue.amazonaws.com"},"Action":"sts:AssumeRole"}]}'
aws iam attach-role-policy --role-name dea-n12-glue-role --policy-arn arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole
aws iam put-role-policy --role-name dea-n12-glue-role --policy-name dea-n12-bucket --policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:GetObject","s3:PutObject","s3:DeleteObject"],"Resource":"arn:aws:s3:::'$B'/*"},{"Effect":"Allow","Action":"s3:ListBucket","Resource":"arn:aws:s3:::'$B'"}]}'
sleep 10
aws glue create-job --name dea-n12-etl --role dea-n12-glue-role --glue-version 6.0 --worker-type G.1X --number-of-workers 2 --timeout 10 \
  --command Name=glueetl,ScriptLocation=s3://$B/scripts/etl_job.py,PythonVersion=3 --tags project=aws-de-labs --query Name --output text

# 3) one manual run on day1.csv
RUN=$(aws glue start-job-run --job-name dea-n12-etl --arguments "{\"--bucket\":\"$B\",\"--key\":\"raw/day1.csv\"}" --query JobRunId --output text); while :; do
  ST=$(aws glue get-job-run --job-name dea-n12-etl --run-id $RUN --query JobRun.JobRunState --output text); echo "$(date +%T) $ST"
  [[ $ST =~ ^(SUCCEEDED|FAILED|ERROR|STOPPED|TIMEOUT)$ ]] && break; sleep 15; done
aws glue get-job-run --job-name dea-n12-etl --run-id $RUN --query 'JobRun.[GlueVersion,WorkerType,NumberOfWorkers,ExecutionTime,ErrorMessage]' --output text
aws s3 ls s3://$B/curated/ --recursive

# 4) Athena: helper q(), database, table with partition projection, first query
q(){ local id=$(aws athena start-query-execution --query-string "$1" --work-group primary \
    --result-configuration OutputLocation=s3://$B/athena-results/ --query QueryExecutionId --output text); local s
  while :; do s=$(aws athena get-query-execution --query-execution-id $id --query QueryExecution.Status.State --output text)
    [[ $s =~ ^(SUCCEEDED|FAILED|CANCELLED)$ ]] && break; sleep 2; done; echo "-- $s"
  if [ $s = SUCCEEDED ]; then aws athena get-query-results --query-execution-id $id --query 'ResultSet.Rows[].Data[*].VarCharValue' --output text | column -t -s $'\t'
  else aws athena get-query-execution --query-execution-id $id --query QueryExecution.Status.StateChangeReason --output text; fi; }
q "CREATE DATABASE IF NOT EXISTS dea_n12"
q "CREATE EXTERNAL TABLE dea_n12.curated_sales (sale_id int, product_id string, category string, amount double)
 PARTITIONED BY (sale_date string) STORED AS PARQUET LOCATION 's3://$B/curated/sales/'
 TBLPROPERTIES ('projection.enabled'='true', 'projection.sale_date.type'='date', 'projection.sale_date.format'='yyyy-MM-dd',
  'projection.sale_date.range'='2026-01-01,NOW', 'storage.location.template'='s3://$B/curated/sales/sale_date=\${sale_date}/')"
q "SELECT sale_date, category, COUNT(*) AS orders, ROUND(SUM(amount), 2) AS revenue FROM dea_n12.curated_sales GROUP BY sale_date, category ORDER BY revenue DESC"

# 5) SNS topic, Step Functions role + state machine
ACCT=$(aws sts get-caller-identity --query Account --output text)
TOPIC=$(aws sns create-topic --name dea-n12-alerts --tags Key=project,Value=aws-de-labs --query TopicArn --output text); echo $TOPIC
sed -e "s#BUCKET#$B#g" -e "s#TOPIC_ARN#$TOPIC#g" pipeline.asl.json > pipeline.json
sed -e "s#BUCKET#$B#g" -e "s#TOPIC_ARN#$TOPIC#g" sfn-policy.json > sfn-policy.final.json
aws iam create-role --role-name dea-n12-sfn-role --tags Key=project,Value=aws-de-labs --query Role.RoleName --output text \
  --assume-role-policy-document '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"states.amazonaws.com"},"Action":"sts:AssumeRole"}]}'
aws iam put-role-policy --role-name dea-n12-sfn-role --policy-name dea-n12-pipeline --policy-document file://sfn-policy.final.json
sleep 10
SM=$(aws stepfunctions create-state-machine --name dea-n12-pipeline --definition file://pipeline.json \
  --role-arn arn:aws:iam::$ACCT:role/dea-n12-sfn-role --tags key=project,value=aws-de-labs --query stateMachineArn --output text); echo $SM
echo "ACCT=$ACCT TOPIC=$TOPIC SM=$SM" >> ~/n12/env.sh

# 6) EventBridge rule: Object Created in this bucket, key prefix raw/ -> start the state machine
aws iam create-role --role-name dea-n12-events-role --tags Key=project,Value=aws-de-labs --query Role.RoleName --output text \
  --assume-role-policy-document '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"events.amazonaws.com"},"Action":"sts:AssumeRole"}]}'
aws iam put-role-policy --role-name dea-n12-events-role --policy-name dea-n12-start-pipeline --policy-document \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"states:StartExecution","Resource":"'$SM'"}]}'
aws events put-rule --name dea-n12-on-upload --tags Key=project,Value=aws-de-labs --query RuleArn --output text --event-pattern \
  '{"source":["aws.s3"],"detail-type":["Object Created"],"detail":{"bucket":{"name":["'$B'"]},"object":{"key":[{"prefix":"raw/"}]}}}'
sleep 10
aws events put-targets --rule dea-n12-on-upload --targets "Id=pipeline,Arn=$SM,RoleArn=arn:aws:iam::$ACCT:role/dea-n12-events-role"

# 7) the good file -> green, then the report
aws s3 cp day2.csv s3://$B/raw/day2.csv
sleep 15; aws stepfunctions list-executions --state-machine-arn $SM --query 'executions[].[name,status,startDate]' --output text
aws stepfunctions list-executions --state-machine-arn $SM --query 'executions[].[name,status,startDate]' --output text
aws s3 ls s3://$B/curated/ --recursive; aws s3 ls s3://$B/reports/
aws s3 cp s3://$B/reports/$(aws s3 ls s3://$B/reports/ | grep '\.csv$' | sort | tail -1 | awk '{print $4}') -

# 8) the bad file -> data quality fails -> red + SNS alert
aws s3 cp day3-bad.csv s3://$B/raw/day3-bad.csv
aws stepfunctions list-executions --state-machine-arn $SM --query 'executions[].[name,status,startDate]' --output text
aws s3 ls s3://$B/curated/ --recursive

# 9) clean-up (reverse order), then count
source ~/n12/env.sh
q "DROP TABLE dea_n12.curated_sales"; q "DROP DATABASE dea_n12"
aws events remove-targets --rule dea-n12-on-upload --ids pipeline --query FailedEntryCount; aws events delete-rule --name dea-n12-on-upload
aws stepfunctions delete-state-machine --state-machine-arn $SM
aws sns delete-topic --topic-arn $TOPIC
aws glue delete-job --job-name dea-n12-etl --query JobName --output text
aws iam delete-role-policy --role-name dea-n12-events-role --policy-name dea-n12-start-pipeline; aws iam delete-role --role-name dea-n12-events-role
aws iam delete-role-policy --role-name dea-n12-sfn-role --policy-name dea-n12-pipeline; aws iam delete-role --role-name dea-n12-sfn-role
aws iam delete-role-policy --role-name dea-n12-glue-role --policy-name dea-n12-bucket
aws iam detach-role-policy --role-name dea-n12-glue-role --policy-arn arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole; aws iam delete-role --role-name dea-n12-glue-role
aws s3 rm s3://$B --recursive --quiet; aws s3api delete-bucket --bucket $B
echo "rules:  $(aws events list-rules --name-prefix dea-n12 --query 'length(Rules)')"
echo "state machines: $(aws stepfunctions list-state-machines --query "length(stateMachines[?starts_with(name,'dea-n12')])")"
echo "topics: $(aws sns list-topics --query "length(Topics[?contains(TopicArn,'dea-n12')])")"
echo "glue jobs: $(aws glue get-jobs --query "length(Jobs[?starts_with(Name,'dea-n12')])")"
echo "running glue jobs anywhere: $(aws glue get-job-runs --job-name dea-n12-etl 2>/dev/null | grep -c RUNNING)"
echo "databases: $(aws glue get-databases --query "length(DatabaseList[?Name=='dea_n12'])")"
echo "roles:  $(aws iam list-roles --query "length(Roles[?starts_with(RoleName,'dea-n12')])")"
echo "buckets: $(aws s3api list-buckets --query "length(Buckets[?starts_with(Name,'dea-n12')])")"
cd ~ && rm -rf ~/n12
