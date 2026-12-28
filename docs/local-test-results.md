# AG GAME local test results and failure cases

Run these two exercises to check that a client can tell a rejected request from a valid one and recognize a repeated settlement. Use the supplied synthetic data on a single computer. No AG GAME account or credentials are required.

## Reproduce the results

From the repository root, start a fresh mock with `python3 examples/mock.py`. Use Python 3.10 or later. Leave that terminal open. The server listens on `127.0.0.1:48765` and keeps its state in memory until you stop it.

1. In a second terminal, run `python3 examples/providers.py` and then `python3 examples/providers.py --invalid`. The second command should exit with an error. The [other clients](../examples/README.md) accept the same switch.
2. Import the [Postman collection](../examples/postman.json) into the desktop app. Use the Collection Runner to run all four requests once, in order, with no environment selected. If you have Newman installed, you can instead run `newman run examples/postman.json`.
3. Compare the results below. Restart the mock before repeating the full exercise to restore the opening balance.

| Case | Request | Expected result |
| --- | --- | --- |
| L1 | Send `{}` to `/game/v5/providers` | HTTP 200, `C10000`, 13 provider names beginning with PGSoft. Java prints the response envelope. PHP, Python and Node.js print the list. |
| L2 | Send `{"invalid":true}` to the same path | HTTP 400, `C10002`, `success` is false. No provider list is returned. The collection treats this rejection as a passing test. |
| L3 | Send the first `/wallet/win` fixture with transaction `txn-demo-002` | HTTP 200, `C10000`. The combined settlement changes the balance from 100.00 to 108.50 after a 10.00 debit and an 18.50 credit. The returned `merchantBetId` is `merchant-bet-demo-001`. |
| L4 | Repeat L3 with only `reqTraceId` changed from `trace-demo-002` to `trace-demo-003` | HTTP 200, `C10000`. The reference and balance must match L3. The mock keeps one confirmed transaction. |

The collection compares the two responses within one run. For a separate check of the stored transaction count, stop the mock and run `python3 examples/test_examples.py` with [all four runtimes](../examples/README.md) available. This suite starts its own server, ignores a first response to simulate a lost reply, and verifies that a conflicting 19.00 win amount returns `C10002` without another balance change.

## Diagnose a mismatch

| Symptom | What to check |
| --- | --- |
| Connection refused | Start the mock on the same computer as the client and check the port. |
| HTTP 403 | Use the supplied numeric loopback address and a desktop client. The mock rejects other host headers and browser-origin requests. |
| HTTP 400 outside L2 | Compare the JSON types and values with the [OpenAPI examples](../examples/openapi.json). The mock accepts one settlement fixture. |
| Missing first result in L4 | Start a complete collection run. Sending one request at a time does not preserve the run variables. |

The HTTP mappings, provider format and single in-memory transaction belong to this demonstration. The [V5.0.0 capability map](api-surface.md) covers 17 operations. Use the [acceptance matrix](wallet-callback-acceptance.md) to plan what remains to be demonstrated in [project testing](faq.md#free-testing).
