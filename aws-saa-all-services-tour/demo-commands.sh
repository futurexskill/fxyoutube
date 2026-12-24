# Console demos are done by clicking (see README). The CLI + CloudFormation demo, in CloudShell (us-east-1):
aws cloudformation deploy --stack-name cloudx-saa-tour-stack --template-file stack.yaml --tags project=cloudx-saa-tour
aws ssm get-parameter --name /cloudx-saa-tour/greeting --query Parameter.Value --output text   # -> hello-from-cloudformation

# Athena query (workgroup cloudx-saa-tour, database cloudx_saa_tour, created by prep.sh)
#   SELECT city, SUM(amount) AS sales FROM orders GROUP BY city ORDER BY sales DESC;
#   -> Denver 150.0, Boston 75.25, Austin 52.49

# Check that nothing is left (after cleanup.sh)
aws resourcegroupstaggingapi get-resources --tag-filters Key=project,Values=cloudx-saa-tour --query 'ResourceTagMappingList[].ResourceARN' --output text
