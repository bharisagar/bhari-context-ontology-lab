import unittest
from infra.build_template import build_template


class InfrastructureTests(unittest.TestCase):
    def test_generated_lambda_uses_project_engine_and_handler(self):
        template = build_template()
        source = template["Resources"]["ContextFunction"]["Properties"]["Code"]["ZipFile"]
        namespace = {"__file__": "index.py"}
        exec(compile(source, "index.py", "exec"), namespace)
        result = namespace["handler"]({"service": "wellness consultation"}, None)
        self.assertEqual(result["results"][0]["provider"], "Sample Provider A")

    def test_no_public_endpoint_is_defined(self):
        types = {item["Type"] for item in build_template()["Resources"].values()}
        self.assertNotIn("AWS::Lambda::Url", types)
        self.assertNotIn("AWS::Lambda::Permission", types)

    def test_model_permission_is_limited_to_profile_and_model(self):
        policies = build_template()["Resources"]["ContextRole"]["Properties"]["Policies"]
        model_policy = next(policy for policy in policies if policy["PolicyName"] == "InvokeApprovedModel")
        statement = model_policy["PolicyDocument"]["Statement"][0]
        self.assertEqual(statement["Action"], ["bedrock:InvokeModel"])
        self.assertTrue(all("nova-micro-v1:0" in item["Fn::Sub"] for item in statement["Resource"]))


if __name__ == "__main__":
    unittest.main()
