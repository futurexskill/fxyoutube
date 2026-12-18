#!/bin/bash

API_URL=$(cat api_url.txt)

curl -s -X POST "$API_URL" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Give me one tip for writing a good prompt."}' | jq
