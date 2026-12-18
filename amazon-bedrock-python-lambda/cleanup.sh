#!/bin/bash
set -e

REGION="us-east-1"

# Find and delete the HTTP API
API_ID=$(aws apigatewayv2 get-apis \
  --region "$REGION" \
  --query "Items[?Name=='bedrock-chat-api'].ApiId | [0]" \
  --output text)

aws apigatewayv2 delete-api \
  --region "$REGION" \
  --api-id "$API_ID"

echo "Deleted API Gateway: bedrock-chat-api ($API_ID)"

# Delete the Lambda function
aws lambda delete-function \
  --region "$REGION" \
  --function-name bedrock-chat

echo "Deleted Lambda function: bedrock-chat"

# The IAM role and its policies are retained
echo "Cleanup complete."
