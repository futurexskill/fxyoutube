import boto3

client = boto3.client("bedrock-runtime", region_name="us-east-1")

response = client.converse_stream(
    modelId="global.amazon.nova-2-lite-v1:0",
    messages=[{
        "role": "user",
        "content": [{"text": "Write a 60-word product description for a smart water bottle."}]
    }],
    inferenceConfig={"maxTokens": 300}
)

for event in response["stream"]:
    if "contentBlockDelta" in event:
        delta = event["contentBlockDelta"]["delta"]
        if "text" in delta:
            print(delta["text"], end="", flush=True)

    if "metadata" in event:
        print("\n\nToken usage:", event["metadata"]["usage"])
