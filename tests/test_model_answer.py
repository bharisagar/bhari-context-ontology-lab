import unittest
from context import load_engine
from model_answer import answer_with_model, MODEL_ID


class StubClient:
    def __init__(self):
        self.calls = []

    def converse(self, **kwargs):
        self.calls.append(kwargs)
        return {"output": {"message": {"content": [{"text": "Sample Provider A offers a wellness consultation."}]}},
                "usage": {"inputTokens": 20, "outputTokens": 10}, "stopReason": "end_turn"}


class ModelAnswerTests(unittest.TestCase):
    def test_model_is_bounded_and_sources_are_returned(self):
        client = StubClient()
        result = answer_with_model(load_engine(), "wellness consultation", client)
        self.assertEqual(client.calls[0]["modelId"], MODEL_ID)
        self.assertEqual(client.calls[0]["inferenceConfig"]["maxTokens"], 128)
        self.assertEqual(result["results"][0]["citation"], "synthetic-service-catalog-v1")

    def test_missing_evidence_does_not_call_model(self):
        client = StubClient()
        result = answer_with_model(load_engine(), "unknown", client)
        self.assertFalse(result["model_used"])
        self.assertEqual(client.calls, [])


if __name__ == "__main__":
    unittest.main()
