# Wallet callback acceptance matrix

Use this worksheet with the platform, integration and operations teams. Agree on the [wallet model](wallet-models.md), callback list, retry policy, test currency, time window and owner for each row before testing. Assign a status of **pending**, **passed**, **failed** or **out of scope** and record why any case is excluded.

## What the local mock can show

| ID | Exercise | Evidence a developer can check |
| --- | --- | --- |
| M1 | [First settlement and replay](local-test-results.md) | One synthetic transaction, two trace IDs, one merchant reference and a closing balance of 108.50. |
| M2 | Run `python3 examples/test_examples.py` with the mock stopped | The suite ignores one reply, recovers the recorded result on retry and rejects a changed amount. The mock balance stays at 108.50. |

Use M1 and M2 to prepare the team. Each applicable project case below needs separate evidence from the agreed test environment. The single-threaded mock resets on restart.

## Project verification

| ID | Case and suggested lead | Acceptance evidence |
| --- | --- | --- |
| W1 | Single wallet · Platform wallet team · Submit an agreed settlement | Match the business transaction and round to the merchant reference. Verify the expected debit and credit against the opening and closing balances. |
| W2 | Single wallet · Platform QA · Deliver the same operation again, including a concurrent retry and a retry after service restart | Compare each trace to the same transaction. Verify one net ledger effect and a consistent result across attempts. Check changed amounts separately under the agreed conflict policy. |
| W3 | Single wallet · Integration team · Withhold a response after the wallet commits | Record the initial unknown state. Recover the original outcome through the agreed lookup or callback recovery procedure. Verify that no second settlement was applied. |
| W4 | Transfer wallet · Integration team · Investigate a timed-out transfer | Preserve `merchantTransactionId`. Check the original transfer through `/game/v5/cash/transaction` and ledger evidence before deciding on any retry. Assign unresolved cases to an owner. |
| W5 | Cancellation or refund · Wallet owner · Confirm eligible states and the applicable workflow first | Where agreed, test `/wallet/cancel` and its replay. Match the reversal to the original entry and check the resulting balance. Test any separate refund process against its own rules. |
| W6 | Reconciliation · Operations · Close a bounded test session | Compare game records, applicable wallet records and the platform ledger by currency and final state. Record counts, amounts, unresolved differences and who will investigate each one. |

## Capture a decision

Use one line per case in a private test record. This synthetic example shows a case awaiting review.

| Case | Build and time window | Masked business ID | Status | Evidence and next owner |
| --- | --- | --- | --- | --- |
| W3 | Demo A, 10:00–10:15 UTC | txn-…002 | Pending | Wallet team to compare the retry with the original ledger entry |

Keep only the masked identifiers, times, result codes and evidence references needed for review. Keep personal data, credentials and full payloads out of the worksheet. Follow the [reconciliation procedure](reliability-and-reconciliation.md) for discrepancies and complete the [integration checklist](integration-checklist.md) before requesting production approval.
