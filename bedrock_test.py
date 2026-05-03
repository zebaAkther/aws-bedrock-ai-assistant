import boto3
import json
from getpass import getpass
from botocore.exceptions import ClientError

# 🔐 Enter credentials
aws_access_key_id = input("Enter AWS Access Key ID: ")
aws_secret_access_key = getpass("Enter AWS Secret Access Key (hidden): ")

# 🔗 Create session
session = boto3.Session(
    aws_access_key_id=aws_access_key_id,
    aws_secret_access_key=aws_secret_access_key,
    region_name="us-east-1"
)

# =========================
# 🔍 Step 1: List available models
# =========================
bedrock = session.client("bedrock")

try:
    response = bedrock.list_foundation_models()

    print("\nAvailable models:\n")
    for model in response["modelSummaries"]:
        print(f"{model['modelId']} (provider: {model['providerName']})")

except ClientError as e:
    print(f"Error listing models: {e}")


# =========================
# 🚀 Step 2: Invoke a model
# =========================
bedrock_runtime = session.client("bedrock-runtime")

# Example prompt (for Meta Llama)
body = {
    "prompt": "Explain Amazon Bedrock in simple terms",
    "max_gen_len": 200,
    "temperature": 0.7,
    "top_p": 0.9
}

try:
    response = bedrock_runtime.invoke_model(
        modelId="meta.llama3-8b-instruct-v1:0",  # ✅ safer working model
        body=json.dumps(body),
        contentType="application/json",
        accept="application/json"
    )

    response_body = json.loads(response["body"].read())
    print("\nResponse:\n")
    print(response_body["generation"])

except ClientError as e:
    print(f"Error invoking model: {e}")