"""Check local HTTP fixtures, Postman requests, callback retries and sample programs."""

import json
import shutil
import subprocess
import sys
import threading
import unittest
from http.client import HTTPConnection

import mock


class Walkthrough(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = mock.server()
        cls.worker = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.worker.join()
        cls.httpd.server_close()

    def send(self, path, body, headers=None):
        connection = HTTPConnection("127.0.0.1", 48765, timeout=3)
        try:
            connection.request("POST", path, body, {"Content-Type": "application/json", **(headers or {})})
            response = connection.getresponse()
            data = response.read()
            return response.status, json.loads(data) if response.status in (200, 400) else None
        finally:
            connection.close()

    def test_requests(self):
        self.httpd.exercise = mock.Exercise()
        collection = json.loads((mock.HERE / "postman.json").read_text(encoding="utf-8"))
        self.assertEqual(len(collection["item"]), 4)
        for item, path, status in zip(collection["item"], [mock.CATALOG] * 2 + [mock.WALLET] * 2, [200, 400, 200, 200]):
            request = item["request"]
            self.assertEqual(request["method"], "POST")
            self.assertEqual(request["url"], "http://127.0.0.1:48765" + path)
            expected = mock.SPEC["paths"][path]["post"]["responses"][str(status)]
            self.assertEqual(self.send(path, request["body"]["raw"]), (status, expected["content"]["application/json"]["example"]))
        self.assertEqual(len(self.httpd.exercise.confirmed), 1)
        self.assertEqual(str(self.httpd.exercise.balance), "108.50")

    def test_retry_fixture(self):
        collection = json.loads((mock.HERE / "postman.json").read_text(encoding="utf-8"))
        first, repeat = [json.loads(item["request"]["body"]["raw"]) for item in collection["item"][2:]]
        self.assertEqual(first, mock.SETTLEMENT)
        self.assertNotEqual(first["reqTraceId"], repeat["reqTraceId"])
        self.assertEqual(repeat, {**first, "reqTraceId": repeat["reqTraceId"]})

    def test_lost_response_and_conflict(self):
        self.httpd.exercise = mock.Exercise()
        self.send(mock.WALLET, json.dumps(mock.SETTLEMENT))  # Ignore the first result.
        retry = {**mock.SETTLEMENT, "reqTraceId": "trace-demo-retry"}
        status, result = self.send(mock.WALLET, json.dumps(retry))
        self.assertEqual(status, 200)
        self.assertEqual(result["data"]["balance"], "108.50")
        self.assertEqual(self.send(mock.WALLET, json.dumps({**retry, "winAmount": "19.00"})), (400, mock.INVALID))
        self.assertEqual(str(self.httpd.exercise.balance), "108.50")

    def test_invalid_requests(self):
        for value in ("{", "[]", "null", " " * 4097):
            self.assertEqual(self.send(mock.CATALOG, value), (400, mock.INVALID))
        self.assertEqual(self.send("/unknown", "{}")[0], 404)
        self.assertEqual(self.send(mock.CATALOG, "{}", {"Origin": "null"})[0], 403)
        self.assertEqual(self.send(mock.CATALOG, "{}", {"Host": "localhost"})[0], 403)

    def test_clients(self):
        for command in ([sys.executable, "providers.py"], ["node", "providers.mjs"], ["php", "providers.php"], ["java", "Providers.java"]):
            with self.subTest(client=command[0]):
                self.assertIsNotNone(shutil.which(command[0]), f"Missing runtime {command[0]}")
                for args in ([], ["--invalid"]):
                    result = subprocess.run(command + args, cwd=mock.HERE, capture_output=True, text=True, timeout=15)
                    if args:
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn("C10002", result.stderr)
                    else:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        output = json.loads(result.stdout)
                        self.assertEqual(output["data"] if isinstance(output, dict) else output, mock.PROVIDERS)


if __name__ == "__main__":
    unittest.main(verbosity=2)
