"""Read the local catalog with Python 3."""

import json
import sys
from http.client import HTTPConnection

connection = HTTPConnection("127.0.0.1", 48765, timeout=3)
try:
    body = {"invalid": True} if "--invalid" in sys.argv else {}
    connection.request("POST", "/game/v5/providers", json.dumps(body), {"Content-Type": "application/json"})
    response = connection.getresponse()
    result = json.load(response)
    if response.status != 200 or result.get("code") != "C10000":
        raise SystemExit(result.get("code", "Unexpected response"))
    print(json.dumps(result["data"]))
finally:
    connection.close()
