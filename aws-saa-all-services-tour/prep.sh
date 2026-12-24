# off-camera prep in CloudShell (us-east-1) for the SAA tour; every resource tagged project=cloudx-saa-tour
B=cloudx-saa-tour-$(date +%Y%m%d)-$RANDOM; echo "B=$B" > ~/saa.env
aws s3api create-bucket --bucket $B --region us-east-1 >/dev/null
aws s3api put-bucket-tagging --bucket $B --tagging 'TagSet=[{Key=project,Value=cloudx-saa-tour}]'
printf 'order_id,city,amount\n1,Austin,42.50\n2,Denver,120.00\n3,Austin,9.99\n4,Boston,75.25\n5,Denver,30.00\n' > orders.csv
aws s3 cp orders.csv s3://$B/orders/orders.csv
aws athena create-work-group --name cloudx-saa-tour --configuration "ResultConfiguration={OutputLocation=s3://$B/athena-results/},EnforceWorkGroupConfiguration=true" --tags Key=project,Value=cloudx-saa-tour
aws glue create-database --database-input '{"Name":"cloudx_saa_tour"}' --tags project=cloudx-saa-tour
aws glue create-table --database-name cloudx_saa_tour --table-input "{\"Name\":\"orders\",\"TableType\":\"EXTERNAL_TABLE\",\"Parameters\":{\"skip.header.line.count\":\"1\",\"classification\":\"csv\"},\"StorageDescriptor\":{\"Columns\":[{\"Name\":\"order_id\",\"Type\":\"int\"},{\"Name\":\"city\",\"Type\":\"string\"},{\"Name\":\"amount\",\"Type\":\"double\"}],\"Location\":\"s3://$B/orders/\",\"InputFormat\":\"org.apache.hadoop.mapred.TextInputFormat\",\"OutputFormat\":\"org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat\",\"SerdeInfo\":{\"SerializationLibrary\":\"org.apache.hadoop.hive.serde2.lazy.LazySimpleSerDe\",\"Parameters\":{\"field.delim\":\",\"}}}}"
echo PREP-DONE $B
