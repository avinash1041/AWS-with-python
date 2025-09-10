import boto3
import json

# Create a Lambda client
lambda_client = boto3.client('lambda', region_name='us-east-1')

# Invoke the Lambda
response = lambda_client.invoke(
    FunctionName='my_lambda_function',   # Lambda function name or ARN
    InvocationType='RequestResponse',    # "Event" for async
    Payload=json.dumps({"key": "value"}) # Input to Lambda
)

# Read response
result = json.loads(response['Payload'].read())
print("Lambda Response:", result)
  

# ******* secornd way *********

import subprocess
import json

command = [
    "aws", "lambda", "invoke",
    "--function-name", "my_lambda_function",
    "--payload", json.dumps({"key": "value"}),
    "response.json"
]

subprocess.run(command)

with open("response.json") as f:
    result = f.read()
    print("Lambda Response:", result)
