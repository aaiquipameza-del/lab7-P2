import awsgi
from app import app

def lambda_handler(event, context):
    if "httpMethod" not in event:
        return {"statusCode": 200, "body": "Lambda ejecutada sin API Gateway"}
    return awsgi.response(app, event, context)
