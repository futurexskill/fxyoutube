# 118 AWS services, hands-on: an SAA-C03 console tour

Every in-scope service of the AWS Certified Solutions Architect Associate (SAA-C03) exam guide, opened in the real AWS console, in
the exam guide's 16 categories. For each service: what it's for, what you see in the console, and the exam keyword that points to it.
The exam itself is scenario-based theory; this tour is the hands-on half, so the service names stick.

- Region: US East (N. Virginia), us-east-1. AWS console + CloudShell (the AWS CLI is already signed in there).
- Every resource is tagged `project=cloudx-saa-tour`. Cost of the whole tour: a few cents (one t3.micro for ~25 minutes,
  free-tier eligible; DynamoDB on-demand, SQS, SNS, Lambda, Athena and CloudFormation pennies or free).
- **Console tour only** (never click Create): services that bill by the hour or need hardware or a contract, for example EMR, MSK,
  OpenSearch, Redshift, MQ, RDS/Aurora, DocumentDB, ElastiCache, Neptune, EKS, SageMaker AI, Outposts, Wavelength, Direct Connect,
  Client VPN, Site-to-Site VPN, Transit Gateway, Network Firewall, CloudHSM, Directory Service, Global Accelerator, Transfer Family,
  Managed Grafana, Snow Family. Don't start free trials (GuardDuty, Macie, Detective, Inspector, Security Hub, QuickSight).
- Tested in December 2026. Console pages change; a few services show notices (Data Pipeline in maintenance mode, Data Exchange
  end-of-support notice, Proton end of support October 2026, Snowball Edge closed to new customers).

## The 118 services, by category
1. **Analytics** (11): Amazon Athena, AWS Data Exchange, AWS Data Pipeline, Amazon EMR, AWS Glue, Amazon Kinesis, AWS Lake Formation, Amazon MSK, Amazon OpenSearch Service, Amazon Quick, Amazon Redshift
2. **Application Integration** (6): Amazon AppFlow, Amazon EventBridge, Amazon MQ, Amazon SNS, Amazon SQS, AWS Step Functions
3. **AWS Cost Management** (4): AWS Budgets, AWS Cost and Usage Report, AWS Cost Explorer, Savings Plans
4. **Compute** (8): AWS Batch, Amazon EC2, Amazon EC2 Auto Scaling, AWS Elastic Beanstalk, AWS Outposts, AWS Serverless Application Repository, VMware Cloud on AWS, AWS Wavelength
5. **Containers** (6): Amazon ECR, Amazon ECS, Amazon ECS Anywhere, Amazon EKS, Amazon EKS Anywhere, Amazon EKS Distro
6. **Database** (8): Amazon Aurora, Amazon Aurora Serverless, Amazon DocumentDB, Amazon DynamoDB, Amazon ElastiCache, Amazon Keyspaces, Amazon Neptune, Amazon RDS
7. **Developer Tools** (1): AWS X-Ray
8. **Front-End Web and Mobile** (3): AWS Amplify, Amazon API Gateway, AWS Device Farm
9. **Machine Learning** (8): Amazon Comprehend, Amazon Lex, Amazon Polly, Amazon Rekognition, Amazon SageMaker AI, Amazon Textract, Amazon Transcribe, Amazon Translate
10. **Management and Governance** (18): AWS Auto Scaling, AWS CLI, AWS CloudFormation, AWS CloudTrail, Amazon CloudWatch, AWS Compute Optimizer, AWS Config, AWS Control Tower, AWS Health Dashboard, AWS License Manager, Amazon Managed Grafana, Amazon Managed Service for Prometheus, AWS Management Console, AWS Organizations, AWS Proton, AWS Service Catalog, AWS Systems Manager, AWS Well-Architected Tool
11. **Media Services** (1): Amazon Kinesis Video Streams
12. **Migration and Transfer** (6): AWS Application Discovery Service, AWS Application Migration Service, AWS DataSync, AWS DMS, AWS Snow Family, AWS Transfer Family
13. **Networking and Content Delivery** (10): AWS Client VPN, Amazon CloudFront, AWS Direct Connect, Elastic Load Balancing, AWS Global Accelerator, AWS PrivateLink, Amazon Route 53, AWS Site-to-Site VPN, AWS Transit Gateway, Amazon VPC
14. **Security, Identity, and Compliance** (19): AWS Artifact, AWS Certificate Manager, AWS CloudHSM, Amazon Cognito, Amazon Detective, AWS Directory Service, AWS Firewall Manager, Amazon GuardDuty, AWS IAM Identity Center, Amazon Inspector, AWS KMS, Amazon Macie, AWS Network Firewall, AWS RAM, AWS Secrets Manager, AWS Security Hub, AWS Shield, AWS WAF, IAM
15. **Serverless** (2): AWS Fargate, AWS Lambda
16. **Storage** (7): AWS Backup, Amazon EBS, Amazon EFS, Amazon FSx, Amazon S3, Amazon S3 Glacier, AWS Storage Gateway

## Files
- `prep.sh`: off-camera prep in CloudShell: a tagged bucket with a 5-row `orders.csv`, an Athena workgroup, a Glue database + table.
- `stack.yaml`: the one-resource CloudFormation template (a Systems Manager parameter).
- `demo-commands.sh`: the CLI + CloudFormation demo, the Athena query, the final tag search.
- `cleanup.sh`: deletes everything the tour created, then runs the tag search.

## Hands-on demos (in this order)
1. **Console orientation**: Region menu, services menu by category, search bar, Billing and Cost Management (month-to-date,
   Bills by service), Free Tier usage.
2. **Athena**: workgroup `cloudx-saa-tour`, `SELECT city, SUM(amount) AS sales FROM orders GROUP BY city ORDER BY sales DESC;`
3. **SNS**: Standard topic `cloudx-saa-tour-topic` (tagged). **SQS**: Standard queue `cloudx-saa-tour-queue` (tagged), then
   *Send and receive messages*: send "Order 1001 is ready to ship", poll, open it.
4. **EC2**: Launch instance `cloudx-saa-tour-web`, Amazon Linux 2023, t3.micro, tag on the instance, no key pair, default
   security group.
5. **ECR**: private repository `cloudx-saa-tour-app`.
6. **DynamoDB**: table `cloudx-saa-tour-orders`, partition key `order_id` (String), default settings (on-demand), tag; Explore
   items → Create item `order_id=1001`, `city=Austin`.
7. **Machine learning, console demos**: Comprehend real-time analysis (entities + sentiment), Translate to Spanish, Polly
   text-to-speech, Rekognition label detection (sample photo), Textract Analyze Document (sample pay stub, Forms tab).
8. **CLI + CloudFormation**: `demo-commands.sh` (deploy `stack.yaml`, read the parameter back).
9. **Lambda**: Author from scratch, `cloudx-saa-tour-fn`, Node.js; Test → status 200, "Hello from Lambda!".
10. Everything else: open its console page, read the landing page, don't create.

## Clean-up checklist
- [ ] `bash cleanup.sh` in CloudShell: EC2 instance (its EBS root volume goes with it), ECR repository, DynamoDB table,
      CloudFormation stack (removes the parameter), Lambda function + its IAM role + log group, SNS topic, SQS queue,
      Athena workgroup, Glue database, S3 bucket.
- [ ] The tag search returns nothing (a *terminated* instance can stay listed for up to about an hour; it costs nothing).
- [ ] Next day: Cost Explorer, yesterday by service: only cents.
