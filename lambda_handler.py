"""Direct AWS Lambda invocation adapter for the synthetic context service.

The function intentionally exposes no URL. AWS IAM must authorize callers.
"""
from context import load_engine
from model_answer import answer_with_model

engine = load_engine()


def handler(event, context):
    if not isinstance(event, dict):
        return {"statusCode": 400, "error": "Expected an object with a service name"}
    try:
        if event.get("mode", "lookup") not in ("lookup", "answer"):
            return {"statusCode": 400, "error": "mode must be lookup or answer"}
        if event.get("mode") == "answer":
            import boto3
            from botocore.config import Config
            client = boto3.client("bedrock-runtime", config=Config(retries={"max_attempts": 2, "mode": "adaptive"}))
            return answer_with_model(engine, event.get("service"), client)
        result = engine.query_service(event.get("service"))
    except ValueError:
        return {"statusCode": 400, "error": "Provide a non-empty service name"}
    return {"statusCode": 200, **result}
