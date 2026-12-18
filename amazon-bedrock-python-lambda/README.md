# Amazon Bedrock tutorial: call LLMs from Python and build your own API with Lambda

Code and prompts for the FutureX Skills hands-on video. Tested in the AWS console and AWS CloudShell in December 2026,
Region **us-east-1** (N. Virginia). Free to use.

Everything runs in the browser: the AWS console and AWS CloudShell.
The calls cost a few cents at most. Step 8 deletes what you create.

## Before you start
- An AWS account, signed in to the console. Region at the top right: United States (N. Virginia).
- Models used: Amazon Nova 2 Lite, OpenAI gpt-oss-120b, Mistral Large 3. Serverless models are enabled the first
  time you call them. (Anthropic's Claude models may ask for a short use-case form the first time.)

## The flow for every file
1. **Ask** an AI assistant (ChatGPT, Claude, ...) for the file. The prompts used in the video are in `prompts/`.
2. **Paste** it into CloudShell: `nano <file>`, paste (Ctrl+V / Cmd+V, confirm *Paste*), save with Ctrl+O, Enter,
   exit with Ctrl+X.
3. **Read** it: `cat -n <file>`. Read every line before you run it.
4. **Run** it.

The files in this folder are exactly what ChatGPT produced in the video. If your assistant writes different code,
compare it with these files before running it.

## Steps
0. Console: search **Bedrock** > **Models** > find **Nova 2 Lite** > copy the model ID; inference routing
   **Global** gives the ID `global.amazon.nova-2-lite-v1:0`.
   Open **CloudShell** (terminal icon in the top bar), then: `mkdir bedrock-lab && cd bedrock-lab`
1. `chat.py` (prompt p1): one Converse call. Run: `python3 chat.py`
2. `compare.py` (p2): the same question to three providers' models. Run: `python3 compare.py`
3. `stream.py` (p3): converse_stream, text printed as it arrives. Run: `python3 stream.py`
4. `create_role.sh` (p4): IAM role `lambda-bedrock-role` (Lambda trust, CloudWatch logs, bedrock-invoke).
   Run: `bash create_role.sh > /dev/null && echo "Role created"`
   (the output contains your account ID). Check:
   `aws iam get-role --role-name lambda-bedrock-role --query Role.RoleName --output text`
   `aws iam list-role-policies --role-name lambda-bedrock-role --query PolicyNames --output text`
   Wait about 10 seconds before deploying.
5. `lambda_function.py` (p5): the Lambda handler. Not run in CloudShell; Lambda runs it.
6. `deploy.sh` (p6): Lambda function `bedrock-chat` + HTTP API `bedrock-chat-api`. Run: `bash deploy.sh | tail -1`
   (prints only the URL, saved to `api_url.txt`). The URL is public: anyone with it can call your API.
7. `test.sh` (p7): POST a prompt with curl. Run: `bash test.sh`
8. `cleanup.sh` (p8): deletes the API and the function. Run: `bash cleanup.sh`
   The IAM role stays (no cost). Delete it in the IAM console if you like (detach the managed policy and delete the
   inline policy first).
