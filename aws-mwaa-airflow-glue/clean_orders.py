# Glue Python shell job dea-n9-clean: read data/orders.csv, keep valid rows, write out/orders_clean.csv
import csv, io, sys
import boto3
from awsglue.utils import getResolvedOptions

args = getResolvedOptions(sys.argv, ["bucket"])
s3 = boto3.client("s3")
body = s3.get_object(Bucket=args["bucket"], Key="data/orders.csv")["Body"].read().decode("utf-8")

rows_in, rows_out = 0, []
for row in csv.DictReader(io.StringIO(body)):
    rows_in += 1
    if not row["amount"] or float(row["amount"]) <= 0:   # drop missing or negative amounts
        continue
    row["status"] = row["status"].strip().upper()         # " Shipped" -> "SHIPPED"
    rows_out.append(row)

out = io.StringIO()
writer = csv.DictWriter(out, fieldnames=["order_id", "customer_id", "amount", "status"])
writer.writeheader()
writer.writerows(rows_out)
s3.put_object(Bucket=args["bucket"], Key="out/orders_clean.csv", Body=out.getvalue().encode("utf-8"))
print(f"read {rows_in} rows, wrote {len(rows_out)} clean rows")
