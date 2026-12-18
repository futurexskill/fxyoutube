import boto3
import time

client = boto3.client("bedrock-runtime", region_name="us-east-1")

models = [
    "global.amazon.nova-2-lite-v1:0",
    "openai.gpt-oss-120b-1:0",
    "mistral.mistral-large-3-675b-instruct"
]

for model in models:
    start = time.perf_counter()

    response = client.converse(
        modelId=model,
        messages=[{
            "role": "user",
            "content": [{"text": "In one sentence: why would a company run several LLMs instead of one?"}]
        }],
        inferenceConfig={"maxTokens": 400}
    )

    elapsed = time.perf_counter() - start
    answer = [b["text"] for b in response["output"]["message"]["content"] if "text" in b][-1]

    print(f"\nModel: {model}")
    print(f"Time: {elapsed:.2f} seconds")
    print(f"Total tokens: {response['usage']['totalTokens']}")
    print(f"Answer: {answer}")
