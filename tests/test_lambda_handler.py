import unittest
from lambda_handler import handler


class LambdaHandlerTests(unittest.TestCase):
    def test_query_returns_evidence(self):
        result = handler({"service": "wellness consultation"}, None)
        self.assertEqual(result["statusCode"], 200)
        self.assertEqual(result["results"][0]["citation"], "synthetic-service-catalog-v1")

    def test_invalid_input_is_rejected(self):
        for event in (None, {}, {"service": ""}, {"service": 3}):
            with self.subTest(event=event):
                self.assertEqual(handler(event, None)["statusCode"], 400)


if __name__ == "__main__":
    unittest.main()
