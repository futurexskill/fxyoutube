# Amazon DynamoDB: Streams to Lambda, Query vs Scan, GSI and TTL (hands-on lab)

Lab files for the FutureX Skills hands-on video.

## What you build
An on-demand DynamoDB table of orders (partition key `customer_id`, sort key `order_ts`). You read it with Query and with Scan and
compare what each one reads, add a global secondary index on `status`, and turn on Time to Live. Then you turn on DynamoDB Streams
(new and old images) and connect a Lambda function that logs every INSERT, MODIFY and REMOVE to CloudWatch Logs, including a TTL
delete made by DynamoDB itself.

- Region: US East (N. Virginia), us-east-1
- Cost: less than a cent. On-demand requests are $0.625 per million writes and $0.125 per million reads; the lab uses a few dozen.
  Storage: 25 GB free a month. GetRecords calls made by a Lambda trigger are not charged. Lambda: a few invocations of a few
  milliseconds, inside the free tier (1 million requests + 400,000 GB-seconds a month).
- Tested in the AWS console in December 2026. Free to use.

## Files in this folder
- `items.json`: the 6 starting items, one per line (paste each into Create item → JSON view). C003's first order has `expires_at` in the past.
- `new-item.json`: the item you add once the trigger is on.
- `lambda_function.py`: the stream logger (prints eventName, Keys, OldImage, NewImage and who made the change).
- `lambda_s3_copy.py` + `s3-copy-policy.json`: optional, for "try it yourself": also write each change to S3.

## Steps
**1. Table**
1. DynamoDB → Tables → **Create table**: name `dea-n7-orders`, partition key `customer_id` (String), sort key `order_ts` (String).
2. Table settings → **Customize settings**: table class DynamoDB Standard, capacity mode **On-demand**, encryption owned by Amazon
   DynamoDB, deletion protection off. Tag `project` = `aws-de-labs` → Create table → wait for **Active**.

**2. Items**
1. Explore table items → **Create item** → JSON view, turn off "View DynamoDB JSON" → paste one line of `items.json` → Create item.
2. Repeat for all 6 lines (3 customers, 2 orders each).

**3. Query vs Scan**
1. Query: `customer_id` = C001 (+ sort key equal to `2026-12-01T10:00:00Z`) → 1 item, 0.5 RCU. Without the sort key → 2 items, 0.5 RCU.
2. Scan with a filter `status` (String) = SHIPPED → 3 returned, **6 scanned**, 2 RCU. A Scan is billed on what it reads, not on
   what it returns.

**4. Index and TTL**
1. Indexes → **Create index**: partition key `status` (String), sort key `order_ts` (String), name `status-index`, projection All.
   Each table write now also writes the index.
2. Additional settings → **Time to Live** → Turn on → attribute `expires_at` → Run preview (1 item, C003's old order) → Turn on TTL.
   Expired items are deleted within a few days, without using write units.
3. When the index is Active: Query → index `status-index`, `status` = SHIPPED, sort descending → 3 returned, 3 scanned, 0.5 RCU.

**5. Stream**
1. Exports and streams → DynamoDB stream details → **Turn on** → view type **New and old images** → Turn on stream.

**6. Lambda function**
1. Lambda → Create function → Author from scratch, name `dea-n7-stream-logger`, runtime: the newest Python (Python 3.15 in the
   video), x86_64, execution role "Create a new role with basic Lambda permissions". Tag `project` → Create function.
2. Code: paste `lambda_function.py` → **Deploy**.
3. Configuration → Permissions → open the role → Add permissions → Attach policies → **AWSLambdaDynamoDBExecutionRole** → Add.

**7. Trigger**
1. Function overview → **Add trigger** → DynamoDB → table `dea-n7-orders`, activate trigger, batch size 100, starting position
   **Latest** → Add → State: Enabled.

**8. Make changes, read the log**
1. Create item `new-item.json` (C004), edit C001's 2026-12-02 order to status SHIPPED, delete C002's 2026-12-03 order.
2. CloudWatch → Log groups → `/aws/lambda/dea-n7-stream-logger` → the log stream: a MODIFY (old PLACED, new SHIPPED), a REMOVE
   (old image only), and possibly a REMOVE by `dynamodb.amazonaws.com`: the TTL delete of C003's old order.
3. In the video the C004 INSERT did not arrive: it was written just before the trigger started reading, and **Latest** delivers only
   changes made after that. Add another item (C005) and its INSERT appears. Use **Trim horizon** to also read the last 24 hours.

**9. Clean-up**
1. Lambda → delete the function (its trigger, logs and role are kept) → Event source mappings → delete the DynamoDB mapping.
2. CloudWatch → delete the log group `/aws/lambda/dea-n7-stream-logger`.
3. IAM → Roles → delete `dea-n7-stream-logger-role-...` → Policies → delete the console-made `AWSLambdaBasicExecutionRole-...`
   (check "Entities attached" is 0 first).
4. DynamoDB → delete the table `dea-n7-orders` (the stream and the index go with it).

## Try it yourself
1. Use `lambda_s3_copy.py` (environment variable `BUCKET`) and add `s3-copy-policy.json` as an inline policy, then check `changes/`.
2. Turn the stream off and on with **Key attributes only**, and compare a MODIFY record.
3. Add an item with `expires_at` one minute ahead, come back the next day, and find its REMOVE by `dynamodb.amazonaws.com`.
