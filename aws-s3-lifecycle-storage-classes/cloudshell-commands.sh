#!/bin/bash
# N11: S3 storage classes + lifecycle rules. Run in AWS CloudShell (us-east-1), one block at a time.
# Replace the bucket name with your own (bucket names are global): dea-n11-life-<date or digits>.
B=dea-n11-life-20261218

# 1. bucket, versioning, tag
aws s3api create-bucket --bucket $B
aws s3api put-bucket-versioning --bucket $B --versioning-configuration Status=Enabled
aws s3api put-bucket-tagging --bucket $B --tagging 'TagSet=[{Key=project,Value=aws-de-labs}]'
aws s3api get-bucket-versioning --bucket $B

# 2. files: three small daily logs (~7.7 KB), one bigger log (~227 KB), a scratch file
for d in 01 02 03; do seq 1 200 | sed "s/^/2026-12-$d INFO GET \/orders request /" > app-2026-12-$d.log; done
seq 1 6000 | sed 's/^/2026-11-30 INFO batch export row /' > app-2026-11-big.log
printf 'id,value\n1,temp\n' > scratch.csv
ls -l

# 3. uploads: Standard (default) and Standard-IA (storage-class option)
aws s3 cp app-2026-12-01.log s3://$B/logs/
aws s3 cp app-2026-12-02.log s3://$B/logs/ --storage-class STANDARD_IA
aws s3 cp app-2026-12-03.log s3://$B/logs/; aws s3 cp app-2026-11-big.log s3://$B/logs/
aws s3 cp scratch.csv s3://$B/tmp/
aws s3api list-objects-v2 --bucket $B --query 'Contents[].[Key,Size,StorageClass]' --output table
# (console: Actions -> Edit storage class -> Glacier Instant Retrieval on app-2026-12-01.log; Show versions)

# 4. lifecycle rules: made in the console in the lab; the same rules from the CLI:
#    aws s3api put-bucket-lifecycle-configuration --bucket $B --lifecycle-configuration file://lifecycle.json
aws s3api put-object-tagging --bucket $B --key tmp/scratch.csv --tagging 'TagSet=[{Key=retention,Value=temp}]'
aws s3api get-object-tagging --bucket $B --key tmp/scratch.csv --query TagSet
aws s3api get-bucket-lifecycle-configuration --bucket $B --query 'Rules[].[ID,Status,Expiration.Days,NoncurrentVersionExpiration.NoncurrentDays]' --output table
aws s3api get-bucket-lifecycle-configuration --bucket $B --query 'Rules[?ID==`logs-tiering`].Transitions[]' --output table
aws s3api get-bucket-lifecycle-configuration --bucket $B --query TransitionDefaultMinimumObjectSize

# 5. clean-up (the lab empties and deletes the bucket in the console; CLI equivalent below)
aws s3api list-object-versions --bucket $B --query '{versions: length(Versions), markers: length(DeleteMarkers || `[]`)}'
aws s3api delete-bucket-lifecycle --bucket $B
# empty every version + delete marker, then the bucket:
aws s3api list-object-versions --bucket $B --query '{Objects: [Versions[], DeleteMarkers[]][][].{Key: Key, VersionId: VersionId}}' --output json > del.json
aws s3api delete-objects --bucket $B --delete file://del.json
aws s3api delete-bucket --bucket $B
aws s3api list-buckets --query "Buckets[?starts_with(Name,'dea-n11')].Name"
rm -f app-2026-12-0?.log app-2026-11-big.log scratch.csv del.json
