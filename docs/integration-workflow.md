# Slots API integration workflow

A reliable integration is easiest to manage as a sequence of scope and evidence gates. Each stage should produce a reviewable output before the next stage adds more configuration or operational risk.

Use the [official integration process](https://aggameapi.com/en/integration-process/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-integration-workflow--integration-process) to plan the rollout with AG GAME. Use the steps below to assign owners and record test results.

For [free testing](faq.md#free-testing), confirm project access and request limits before connecting to the test environment. Production access requires separate approval.

Last reviewed: 2026-12-28

## 1. Scope the first deliverable

Confirm the first content set, target language and currency, intended region, wallet model, platform return path, and expected launch sequence. Organize providers and titles as a delivery list.

**Evidence:** a written scope, named owners, open questions, and later-phase items.

## 2. Map the existing platform

Document player identity, login and session rules, the authoritative balance, ledger writes, transaction identifiers, callback handling, logs, and support tools. The goal is to locate every system boundary that the API will cross.

**Evidence:** a responsibility map and the proposed mapping between platform records and API request identities.

## 3. Confirm the technical package

Use the V5.0.0 public surface for orientation, then map the specification, environment information, credentials, allowlist requirements, and callback responsibilities into the project. Keep test and production values separate.

**Evidence:** versioned technical inputs with an owner and review date; credentials stored in the designated secret-management system.

## 4. Prove the shortest end-to-end path

Start with a bounded content lookup, one player session, the chosen wallet path, and a corresponding record lookup. Preserve the request identity and timestamps needed to trace that path across both systems.

**Evidence:** a reproducible test case that links the session, wallet event, and resulting records using redacted player data.

## 5. Test failure and recovery

Exercise duplicate requests, client and server timeouts, delayed callbacks, rejected operations, unknown transaction states, session expiry, and record differences. Define when to retry, when to query, and when to escalate.

**Evidence:** deterministic expected outcomes and recovery steps for each material failure class.

## 6. Complete launch review

Recheck content scope, environment separation, monitoring, alerting, access control, logs, reconciliation ownership, incident contacts, recovery, and regional launch requirements.

**Evidence:** a signed launch checklist and a rollback or traffic-stop decision path.

## Responsibility handoff

| Role | Primary responsibility |
| --- | --- |
| Product or platform owner | Confirm the desired content, market context, priority, and acceptance outcome. |
| Engineering owner | Implement identity, session, wallet, retry, and record behavior. |
| Operations owner | Prepare monitoring, reconciliation, incident evidence, and manual handling. |
| AG GAME technical contact | Map the protocol, environment, account configuration, and integration findings. |

Use the [integration checklist](integration-checklist.md) to turn these stages into an implementation and acceptance plan.
