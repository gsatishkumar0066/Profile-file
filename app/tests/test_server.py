import json
import sys
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from server import Handler, ThreadingHTTPServer

class ServiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()

    def test_health_and_readiness(self):
        for path in ("/healthz", "/readyz"):
            with urlopen(self.base + path, timeout=2) as resp:
                self.assertEqual(resp.status, 200)
                self.assertEqual(json.load(resp)["status"], "ok")

    def test_root(self):
        with urlopen(self.base, timeout=2) as resp:
            self.assertEqual(json.load(resp)["service"], "devops-lab")

    def test_not_found(self):
        with self.assertRaises(HTTPError) as exc:
            urlopen(self.base + "/missing", timeout=2)
        self.assertEqual(exc.exception.code, 404)

    def test_metrics(self):
        with urlopen(self.base + "/healthz", timeout=2): pass
        with urlopen(self.base + "/metrics", timeout=2) as resp:
            self.assertIn('http_requests_total{route="/healthz",status="200"}', resp.read().decode())

if __name__ == "__main__": unittest.main()
