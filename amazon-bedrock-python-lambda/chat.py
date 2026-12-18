import boto3

client = boto3.client("bedrock-runtime", region_name="us-east-1")

response = client.converse(
    modelId="global.amazon.nova-2-lite-v1:0",
    system=[
        {"text": "You are a helpful assistant. Answer in two sentences."}
    ],
    messages=[
        {
            "role": "user",
            "content": [{"text": "What is Amazon Bedrock?"}]
        }
    ],
    inferenceConfig={
        "maxTokens": 300,
        "temperature": 0.3
    }
)

print(response["output"]["message"]["content"][0]["text"])
print(response["usage"])
