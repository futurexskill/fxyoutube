import json
import os

import boto3

s3 = boto3.client("s3")
BUCKET = os.environ["BUCKET"]          # set in Configuration -> Environment variables


def lambda_handler(event, context):
    """Optional: also write each change to s3://BUCKET/changes/<event id>.json."""
    records = event.get("Records", [])
    for record in records:
        print(json.dumps({"event": record["eventName"], "keys": record["dynamodb"].get("Keys")}))
        s3.put_object(Bucket=BUCKET, Key=f"changes/{record['eventID']}.json",
                      Body=json.dumps(record).encode(), ContentType="application/json")
    return {"processed": len(records)}
