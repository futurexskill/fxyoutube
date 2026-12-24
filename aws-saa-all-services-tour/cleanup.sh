# CloudX SAA tour - delete everything the tour created (run in CloudShell, us-east-1)
source ~/saa.env   # B=<tour bucket>
T=cloudx-saa-tour
echo "== EC2 =="; aws ec2 terminate-instances --instance-ids $(aws ec2 describe-instances --filters Name=tag:project,Values=$T Name=instance-state-name,Values=pending,running,stopped --query 'Reservations[].Instances[].InstanceId' --output text) --query 'TerminatingInstances[].CurrentState.Name' --output text
echo "== ECR =="; aws ecr delete-repository --repository-name $T-app --force --query repository.repositoryName --output text
echo "== DynamoDB =="; aws dynamodb delete-table --table-name $T-orders --query TableDescription.TableStatus --output text
echo "== CloudFormation (+ SSM parameter) =="; aws cloudformation delete-stack --stack-name $T-stack && aws cloudformation wait stack-delete-complete --stack-name $T-stack && echo deleted
echo "== Lambda + role + logs =="; ROLE=$(aws lambda get-function-configuration --function-name $T-fn --query Role --output text | awk -F/ '{print $NF}')
aws lambda delete-function --function-name $T-fn && echo function deleted
for p in $(aws iam list-attached-role-policies --role-name $ROLE --query 'AttachedPolicies[].PolicyArn' --output text); do aws iam detach-role-policy --role-name $ROLE --policy-arn $p; case $p in *:aws:policy/*) ;; *) aws iam delete-policy --policy-arn $p;; esac; done
for p in $(aws iam list-role-policies --role-name $ROLE --query PolicyNames --output text); do aws iam delete-role-policy --role-name $ROLE --policy-name $p; done
aws iam delete-role --role-name $ROLE && echo role deleted
aws logs delete-log-group --log-group-name /aws/lambda/$T-fn 2>/dev/null; echo logs cleaned
echo "== SNS + SQS =="; aws sns delete-topic --topic-arn $(aws sns list-topics --query "Topics[?ends_with(TopicArn,':$T-topic')].TopicArn" --output text) && echo topic deleted
aws sqs delete-queue --queue-url $(aws sqs get-queue-url --queue-name $T-queue --query QueueUrl --output text) && echo queue deleted
echo "== Athena + Glue + S3 =="; aws athena delete-work-group --work-group $T --recursive-delete-option && echo workgroup deleted
aws glue delete-database --name cloudx_saa_tour && echo glue database deleted
aws s3 rb s3://$B --force | tail -1
echo "== Tag search: project=$T =="; aws resourcegroupstaggingapi get-resources --tag-filters Key=project,Values=$T --query 'ResourceTagMappingList[].ResourceARN' --output text
