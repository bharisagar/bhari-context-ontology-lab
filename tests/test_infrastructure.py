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


if __name__ == "__main__":
    unittest.main()
