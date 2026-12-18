import json


def lambda_handler(event, context):
    """Log every change that DynamoDB Streams sends: INSERT, MODIFY or REMOVE."""
    records = event.get("Records", [])
    for record in records:
        change = record["dynamodb"]
        line = {
            "event": record["eventName"],                 # INSERT | MODIFY | REMOVE
            "keys": change.get("Keys"),
            "old": change.get("OldImage"),                # MODIFY and REMOVE only
            "new": change.get("NewImage"),                # INSERT and MODIFY only
            "by": record.get("userIdentity", {}).get("principalId", "user"),  # dynamodb.amazonaws.com = TTL delete
        }
        print(json.dumps(line))
    return {"processed": len(records)}
