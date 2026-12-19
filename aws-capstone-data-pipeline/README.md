# AWS event-driven data pipeline (S3 → EventBridge → Step Functions → Glue Data Quality → Athena → SNS)

## What you build
A sales file lands in `raw/` of an S3 bucket. EventBridge sees the *Object Created* event and starts a Step Functions state machine:
1. **Glue ETL + quality gate**: a Glue 6.0 Spark job (2 × G.1X) reads the CSV, fixes the types, and runs three Glue Data Quality
   rules on the data as it arrived: `RowCount > 0`, `IsComplete "product_id"`, `ColumnValues "amount" > 0`. If any rule fails, the
   script raises an error: the job fails and nothing is written. Otherwise it writes Parquet to `curated/sales/`, one folder per
   `sale_date` (dynamic partition overwrite: re-running a day replaces it).
2. **Athena daily summary**: revenue by category for the latest day, written as CSV to `reports/`.
3. **On failure**: `Catch` → SNS Publish (the cause in the message) → a Fail state, so the run shows red.

`day2.csv` goes green and produces a report; `day3-bad.csv` (negative amounts, a missing product ID) fails the gate: DQ 1 of 3, red
run, SNS alert, nothing written to `curated/`.

- Region: US East (N. Virginia), us-east-1. CloudShell + the Glue, Step Functions consoles.
- Cost: about 7 cents (Glue 6.0 at $0.308 per DPU-hour, per second, 1-minute minimum: ~800 DPU-seconds for 3 runs; Athena,
  Step Functions (free tier), EventBridge and SNS ≈ $0). **Delete everything at the end.**
- Tested in December 2026.

## Files
- `day1.csv`, `day2.csv`, `day3-bad.csv`: the sales files (the third one is deliberately bad).
- `etl_job.py`: the Glue job script (arguments `--bucket` and `--key`, EvaluateDataQuality gate, Parquet by `sale_date`).
- `pipeline.asl.json`: the state machine (`glue:startJobRun.sync` → `athena:startQueryExecution.sync`, Catch → `sns:publish` → Fail).
  `BUCKET` and `TOPIC_ARN` are filled in with `sed` (step 5 of the commands).
- `sfn-policy.json`: the Step Functions role's permissions (Glue job runs, Athena, the catalog, this bucket, this topic).
- `cloudshell-commands.sh`: every command from the lab, in order, including clean-up and the zero counts.

## Notes
- Bucket → EventBridge notifications: `put-bucket-notification-configuration` with `{"EventBridgeConfiguration":{}}`
  (console: Properties → Event notifications → Amazon EventBridge → On). It can take a few minutes to start sending events.
- The EventBridge rule filters on `"key": [{"prefix": "raw/"}]`: Glue (`curated/`) and Athena (`reports/`) write to the same bucket,
  and without the filter each output would start the pipeline again.
- The Athena table uses **partition projection** (`projection.sale_date.type = date`), so new `sale_date` folders are queryable at once,
  with no crawler and no `MSCK REPAIR TABLE`.
- Set the Glue worker count explicitly: the default is 10 DPU, five times the cost of 2.
- Step Functions deletes state machines asynchronously: the list can show it for a few seconds after `delete-state-machine`.
- Clean-up leaves only the shared Glue default log groups (`/aws-glue/jobs/output`, `/aws-glue/jobs/error`) and the Data Quality
  result history, which have no hourly cost. Delete the log streams if you want them gone.

## Try it yourself
- Subscribe your own email address to the `dea-n12-alerts` topic and upload `day3-bad.csv` again.
- Add a `Retry` block to the Glue task (for example 2 attempts, backoff 2) so a short outage doesn't fail the run.
- Feed `raw/` from a Firehose stream instead of uploads.
