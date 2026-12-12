"""Direct AWS Lambda invocation adapter for the synthetic context service.

The function intentionally exposes no URL. AWS IAM must authorize callers.
"""
from context import load_engine

engine = load_engine()


def handler(event, context):
    if not isinstance(event, dict):
        return {"statusCode": 400, "error": "Expected an object with a service name"}
    try:
        result = engine.query_service(event.get("service"))
    except ValueError:
        return {"statusCode": 400, "error": "Provide a non-empty service name"}
    return {"statusCode": 200, **result}
