# AG GAME local integration exercises

A developer can read provider names, check a rejected request and replay a settlement without an AG GAME account. The examples run on the same computer and require no credentials. Use only the synthetic values supplied here.

The [OpenAPI description](openapi.json) and [Postman collection](postman.json) cover two local exercises. For all 17 capabilities, see the [scope table](../docs/api-surface.md). For representative fields, signing and error codes, see the [V5.0.0 reference](https://aggameapi.com/en/api-docs/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=examples-readme--api-docs). Your implementation package defines live hosts, authentication, field constraints and callback responsibilities.

## Read the provider list

From the repository root, run Python 3.10 or later in one terminal.

```sh
python3 examples/mock.py
```

The server listens only on `127.0.0.1:48765`. Leave it running and choose one command in another terminal. The examples use the standard libraries in each runtime.

| Runtime | Command |
| --- | --- |
| PHP 8 CLI with HTTP streams | `php examples/providers.php` |
| Node.js 18 or later | `node examples/providers.mjs` |
| JDK 17 or later | `java examples/Providers.java` |
| Python 3.10 or later | `python3 examples/providers.py` |

Each program sends an empty object to the local `POST /game/v5/providers` exercise. The mock reads the [public catalog](../data/game-catalog.json) and returns the 13 provider names in order, beginning with PGSoft. Java prints the full JSON envelope. The other three print the name list.

Append `--invalid` to any command. The example should exit with an error containing `C10002`. The empty object, list format, deliberately invalid input and HTTP status mapping belong only to this exercise. In a real integration, check both transport and business status.

## Replay a settlement

Import [postman.json](postman.json) into a desktop Postman client and run its four requests in order against the local mock. Keep the loopback address unchanged. The first two requests test the provider list and the invalid input. The last two use the published `/wallet/win` callback example.

| Request | What to check |
| --- | --- |
| First settlement | Starting at 100.00, the synthetic combined settlement deducts 10.00 and adds 18.50. The confirmed balance is 108.50. |
| Repeat settlement | The request has a fresh `reqTraceId` and the original `transactionId`. The response repeats the same merchant reference and 108.50 balance. |

The mock handles one published transaction, stores results in memory and resets on restart. A deployed wallet needs durable, atomic transaction handling, authorization, signature verification and concurrent retry tests. Discuss the applicable callback list with the project team.

Run the entire collection in one desktop Collection Runner session. The repeat request compares its input and response to the first settlement using variables scoped to that run. See the [expected results and troubleshooting steps](../docs/local-test-results.md) and [project acceptance matrix](../docs/wallet-callback-acceptance.md).

## Interpret failures

| Result | Next step |
| --- | --- |
| `C10000` | Record the confirmed result for the original business transaction. |
| `C10002` | Compare the field names and value types with the agreed schema. |
| `C10004` | In a signed integration, check signing order and exact body bytes. The local exercise has no signing step. |
| Transfer timeout | Preserve the original `merchantTransactionId`. Query `/game/v5/cash/transaction` and reconcile before deciding whether to retry. |

For the complete procedure, see [reliability and reconciliation](../docs/reliability-and-reconciliation.md).

## Run the checks

Stop the mock with Ctrl+C, then run `python3 examples/test_examples.py` with all four runtimes on your PATH. The tests start their own local server, replay the Postman inputs, simulate a lost response, reject a conflicting amount and exercise both branches of each sample. They make no calls to AG GAME systems.
