"""Loopback demonstration for synthetic inputs only. No external services."""

import json
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG = "/game/v5/providers"
WALLET = "/wallet/win"
SPEC = json.loads((HERE / "openapi.json").read_text(encoding="utf-8"))
SETTLEMENT = SPEC["paths"][WALLET]["post"]["requestBody"]["content"]["application/json"]["example"]
INVALID = {"success": False, "code": "C10002", "msg": "Request parameter error"}
CATALOG_DATA = json.loads((HERE.parent / "data/game-catalog.json").read_text(encoding="utf-8"))
PROVIDERS = [entry["name"] for entry in CATALOG_DATA["providers"]]


class Exercise:
    """Single-threaded demonstration with one published settlement fixture."""

    def __init__(self):
        self.confirmed = {}
        self.balance = Decimal("100.00")

    def process(self, path, body):
        if path == CATALOG and body == {}:
            return 200, {"success": True, "code": "C10000", "data": PROVIDERS}
        if path != WALLET or not isinstance(body, dict):
            return 400, INVALID
        trace = body.get("reqTraceId")
        if not isinstance(trace, str) or not trace.startswith("trace-demo-"):
            return 400, INVALID
        # Only accept the synthetic fixture, allowing a new request ID on retry.
        expected = {**SETTLEMENT, "reqTraceId": trace}
        if json.dumps(body, sort_keys=True) != json.dumps(expected, sort_keys=True):
            return 400, INVALID
        transaction = body["transactionId"]
        if transaction not in self.confirmed:
            self.balance += Decimal(body["winAmount"]) - Decimal(body["betAmount"])
            self.confirmed[transaction] = {
                "code": "C10000",
                "msg": "Request succeeded",
                "success": True,
                "data": {
                    "merchantBetId": "merchant-bet-demo-001",
                    "balance": str(self.balance),
                },
            }
        return 200, self.confirmed[transaction]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        # Restrict the demonstration to explicit loopback requests.
        if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or self.headers.get("Origin"):
            self.send_error(403)
            return
        if self.path not in (CATALOG, WALLET):
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if self.headers.get_content_type() != "application/json" or not 0 < length <= 4096:
                raise ValueError
            payload = json.loads(self.rfile.read(length))
            status, result = self.server.exercise.process(self.path, payload)
        except (ValueError, RecursionError):
            status, result = 400, INVALID
        data = json.dumps(result).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def server():
    httpd = HTTPServer(("127.0.0.1", 48765), Handler)
    httpd.exercise = Exercise()
    return httpd


if __name__ == "__main__":
    with server() as httpd:
        print("Local exercises ready on 127.0.0.1:48765. Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
