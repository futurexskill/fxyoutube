#!/bin/bash
set -e

REGION="us-east-1"
FUNCTION_NAME="bedrock-chat"

# Get the IAM role ARN
ROLE_ARN=$(aws iam get-role \
  --role-name lambda-bedrock-role \
  --query 'Role.Arn' --output text)

# Package the Lambda function
zip function.zip lambda_function.py

# Create the Lambda function
FUNCTION_ARN=$(aws lambda create-function \
  --region "$REGION" \
  --function-name "$FUNCTION_NAME" \
  --runtime python3.13 \
  --handler lambda_function.lambda_handler \
  --role "$ROLE_ARN" \
  --timeout 30 \
  --memory-size 256 \
  --zip-file fileb://function.zip \
  --query 'FunctionArn' --output text)

# Wait until the Lambda function is active
aws lambda wait function-active-v2 \
  --region "$REGION" \
  --function-name "$FUNCTION_NAME"

# Create an HTTP API using quick create
API_ID=$(aws apigatewayv2 create-api \
  --region "$REGION" \
  --name bedrock-chat-api \
  --protocol-type HTTP \
  --target "$FUNCTION_ARN" \
  --query 'ApiId' --output text)

# Get the AWS account ID
ACCOUNT_ID=$(aws sts get-caller-identity \
  --query 'Account' --output text)

# Allow API Gateway to invoke the Lambda function
aws lambda add-permission \
  --region "$REGION" \
  --function-name "$FUNCTION_NAME" \
  --statement-id apigateway-invoke \
  --action lambda:InvokeFunction \
  --principal apigateway.amazonaws.com \
  --source-arn "arn:aws:execute-api:${REGION}:${ACCOUNT_ID}:${API_ID}/*/*"

# Retrieve the API URL (public and unauthenticated)
API_URL=$(aws apigatewayv2 get-api \
  --region "$REGION" \
  --api-id "$API_ID" \
  --query 'ApiEndpoint' --output text)

# Print and save the API URL
echo "$API_URL" | tee api_url.txt
