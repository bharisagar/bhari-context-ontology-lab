import copy
import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import Request, urlopen
from urllib.error import HTTPError

from app import Handler
from context import ContextEngine, load_engine


class ContextTests(unittest.TestCase):
    def setUp(self):
        self.engine = load_engine()

    def test_returns_provider_and_source(self):
        result = self.engine.query_service(" Wellness Consultation ")
        self.assertEqual(result["results"][0]["provider"], "Sample Provider A")
        self.assertEqual(result["results"][0]["citation"], "synthetic-service-catalog-v1")

    def test_missing_service_returns_no_match(self):
        self.assertEqual(self.engine.query_service("unknown")["results"], [])

    def test_invalid_relation_is_rejected(self):
        graph = copy.deepcopy(self.engine.graph)
        graph["relationships"][0]["from"] = "service-1"
        with self.assertRaises(ValueError):
            ContextEngine(self.engine.ontology, graph)

    def test_http_query(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_port}"
            request = Request(base + "/context", data=json.dumps({"service": "wellness consultation"}).encode(),
                              headers={"Content-Type": "application/json"}, method="POST")
            with urlopen(request) as response:
                self.assertEqual(json.load(response)["results"][0]["provider"], "Sample Provider A")
            bad = Request(base + "/context", data=b'{}', method="POST")
            with self.assertRaises(HTTPError) as error:
                urlopen(bad)
            self.assertEqual(error.exception.code, 400)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == "__main__":
    unittest.main()
