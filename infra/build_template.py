"""Build a CloudFormation template for the private, synthetic-data Lambda PoC."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build_template():
    engine = (ROOT / "context.py").read_text(encoding="utf-8").split("\ndef load_engine():", 1)[0]
    handler = (ROOT / "lambda_handler.py").read_text(encoding="utf-8")
    handler = handler.replace("from context import load_engine\n\nengine = load_engine()", "")
    ontology = json.dumps(json.loads((ROOT / "data/ontology.json").read_text(encoding="utf-8")))
    graph = json.dumps(json.loads((ROOT / "data/graph.json").read_text(encoding="utf-8")))
    source = engine + "\nengine = ContextEngine(json.loads(" + repr(ontology) + "), json.loads(" + repr(graph) + "))\n" + handler
    if len(source.encode("utf-8")) > 4096:
        raise ValueError("Inline Lambda source exceeds CloudFormation's 4096-byte limit")
    return {
        "AWSTemplateFormatVersion": "2010-09-09",
        "Description": "Synthetic context service using a private IAM-invoked Lambda for a small PoC.",
        "Metadata": {"AWSToolsMetrics": {"AWSAgentToolkit": "aws-cloudformation@3"}},
        "Resources": {
            "ContextLogGroup": {
                "Type": "AWS::Logs::LogGroup",
                "Metadata": {"com.aws.cloudformation.Context": {"why": "Limit log lifetime for synthetic PoC", "must": ["Do not log sensitive data"]}},
                "Properties": {"LogGroupName": {"Fn::Sub": "/aws/lambda/${AWS::StackName}-context"}, "RetentionInDays": 7}
            },
            "ContextRole": {
                "Type": "AWS::IAM::Role",
                "Metadata": {"com.aws.cloudformation.Context": {"why": "Execution role grants only write access to the function log group", "must": ["No application data access"]}},
                "Properties": {
                    "AssumeRolePolicyDocument": {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"Service": "lambda.amazonaws.com"}, "Action": "sts:AssumeRole"}]},
                    "Policies": [{"PolicyName": "WriteContextLogs", "PolicyDocument": {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Action": ["logs:CreateLogStream", "logs:PutLogEvents"], "Resource": {"Fn::GetAtt": ["ContextLogGroup", "Arn"]}}]}}]
                }
            },
            "ContextFunction": {
                "Type": "AWS::Lambda::Function",
                "Metadata": {"com.aws.cloudformation.Context": {"why": "Expose deterministic context lookup through IAM-authorized invocation", "must": ["No function URL", "Synthetic data only"]}},
                "Properties": {
                    "FunctionName": {"Fn::Sub": "${AWS::StackName}-context"},
                    "Runtime": "python3.12", "Handler": "index.handler", "MemorySize": 128,
                    "Timeout": 5,
                    "Role": {"Fn::GetAtt": ["ContextRole", "Arn"]}, "Code": {"ZipFile": source}
                }
            }
        },
        "Outputs": {"FunctionName": {"Value": {"Ref": "ContextFunction"}}}
    }


if __name__ == "__main__":
    output = ROOT / "infra" / "template.generated.json"
    output.write_text(json.dumps(build_template(), indent=2), encoding="utf-8")
    print(f"Generated {output}")
