import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import Request, urlopen

from rednote_lab.server import AppHandler


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), AppHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_health(self):
        with urlopen(f"{self.base_url}/api/health", timeout=3) as response:
            payload = json.load(response)
        self.assertEqual(payload["status"], "ok")

    def test_generate_local_plan(self):
        body = json.dumps(
            {
                "product": "测试产品",
                "audience": "测试用户",
                "pain_point": "测试问题",
                "selling_points": ["可拍卖点"],
                "evidence": ["公开规格页"],
                "duration_seconds": 30,
                "engine": "local",
            }
        ).encode("utf-8")
        request = Request(
            f"{self.base_url}/api/generate",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=3) as response:
            payload = json.load(response)
        self.assertEqual(payload["meta"]["engine"], "local-rules-v1")
        self.assertGreaterEqual(len(payload["shots"]), 4)


if __name__ == "__main__":
    unittest.main()

