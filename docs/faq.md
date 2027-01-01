# AG GAME Slots API integration FAQ

[中文常见问题](faq.zh-CN.md) · [Integration guide](../README.md) · [AG GAME](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--home)

Last reviewed: 2026-12-28

## What is a slot game aggregator?

A slot game aggregator connects a platform to games from multiple providers through one integration. AG GAME’s [provider directory](game-providers.md) lists 13 studios. The [Slots API](https://aggameapi.com/en/slots-api/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--slots-api) lets the platform discover games, start sessions and look up game records.

## How do I integrate multiple providers through one API?

Choose the first providers and titles, agree on a wallet model and map player identities. Use the [catalog and session endpoints](api-surface.md) to list providers, browse categories, retrieve games and launch a session. Then test a round for each selected provider and match the result to the wallet ledger. See the [integration process](https://aggameapi.com/en/integration-process/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--integration-process).

## Does the catalog show what my merchant account can launch?

The [December 15, 2026 catalog](game-catalog.md) lists 1,459 entries. Confirm titles, versions, languages, wallet support and the full [region and currency code](https://aggameapi.com/en/supported-countries/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--supported-countries) for each market during onboarding. A catalog entry alone does not establish merchant activation.

## What is the difference between a seamless wallet and a transfer wallet?

With a **single wallet**, also called a **seamless wallet**, the merchant platform normally holds the player balance and handles callbacks during play. With a **transfer wallet**, the platform moves funds into and out of a separate game wallet. [Compare the two models](https://aggameapi.com/en/insights/wallet-models-for-slots-api/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--wallet-models-for-slots-api) to decide which ledger your team needs to reconcile.

## Can I test without production credentials?

Yes. Start the [local mock](../examples/README.md) with `python3 examples/mock.py` from the repository root. In another terminal run `python3 examples/providers.py`. Expect 13 names starting with PGSoft. The [OpenAPI file](../examples/openapi.json) and [Postman collection](../examples/postman.json) cover two local exercises with synthetic data. They do not test connectivity to AG GAME or merchant permissions.

<a name="free-testing"></a>

## What does free testing include?

AG GAME offers free testing of the integration and game experience in a project test environment. Prepare provider names, game IDs, currency codes and the wallet model. Agree on test credentials and request limits with the project team. The local examples above run independently of that environment.

Production access requires separate approval. Before launch, agree on [commercial terms](https://aggameapi.com/en/slots-api/pricing/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--pricing) and confirm wallet configuration, merchant activation, content rights and regional requirements for the selected games. See the [launch checklist](integration-checklist.md).

## What if a settlement callback arrives twice?

In the local Postman exercise, the first settlement changes the balance from 100.00 to 108.50 (100.00 − 10.00 + 18.50). The retry has a new `reqTraceId` and the same `transactionId`. It returns the same merchant reference and **108.50**. For a deployed wallet, persist transaction outcomes and test concurrent retries and conflicting amounts against the agreed protocol.

## Can I retry a transfer after a timeout?

Check the original outcome first. A timeout can occur after funds have moved. Keep the original `merchantTransactionId`, query the transfer status and compare it with your ledger before deciding whether to retry. See [reliability and reconciliation](reliability-and-reconciliation.md).

## What must an existing platform verify before launch?

Map player identity, sessions, wallet callbacks and record lookup. Test game launch, duplicate handling, timeouts, balances and recovery. Confirm environment separation, monitoring, redacted logs and a rollback plan using the [integration checklist](integration-checklist.md).

## Where do I find the production configuration?

The [V5.0.0 reference](https://aggameapi.com/en/api-docs/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq--api-docs) covers 17 capabilities, signing, representative fields and redacted examples. It is not the complete production protocol. The project team supplies the host, credentials, complete field constraints, final callbacks and production settings through the controlled implementation process.

## Is it unsafe to publish approved endpoint paths and the HMAC algorithm?

Approved endpoint paths and the HMAC algorithm do not need to be secret. Security depends on keeping the signing key in a controlled server environment and enforcing timestamp freshness, nonce uniqueness, authorization, resource limits, and monitoring on the server. The public guide withholds exact paths for the higher-risk fund-recovery and merchant-configuration operations; public examples contain placeholders, not usable credentials.

## Can credentials or transaction examples be posted in an issue?

Keep secrets, merchant codes, production hosts, callback hosts, player data, and real transaction records in the designated private support channel. Do not post signing keys, full signatures, tokens, complete payloads, or unredacted logs in an issue, ticket, or chat. Follow the repository [security policy](../SECURITY.md).
