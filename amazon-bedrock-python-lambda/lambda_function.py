import json
import boto3

client = boto3.client("bedrock-runtime", region_name="us-east-1")
MODEL_ID = "global.amazon.nova-2-lite-v1:0"

def lambda_handler(event, context):
    body = json.loads(event.get("body") or "{}")
    prompt = body.get("prompt", "Say hello.")

    response = client.converse(
        modelId=MODEL_ID,
        system=[
            {"text": "Answer in at most two short sentences, plain text."}
        ],
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={"maxTokens": 300}
    )

    answer = [
        block["text"]
        for block in response["output"]["message"]["content"]
        if "text" in block
    ][-1]

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({
            "model": MODEL_ID,
            "answer": answer
        })
    }
