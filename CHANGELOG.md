# Changelog

All material public-content changes are recorded here. Dates use the Asia/Shanghai project timezone.

## [Unreleased]
## [1.3.0] - 2027-01-02

- Added bilingual shortcuts to the game catalog and provider pages. Website links now identify the referring guide and link placement.

## [1.2.0] - 2026-12-28

- Added reproducible local test results and a project wallet acceptance matrix.
- Extended the four Postman requests to check provider data, rejection behavior, business status and settlement identity across retries. Updated the local OpenAPI descriptions. The public protocol remains V5.0.0.

### Brand and testing scope

- Unified the AG GAME name across both guide languages and linked both guides to the official GitHub profile and website. Existing page paths and previous section anchors remain available.
- Clarified how local examples, free project testing and production approval differ. The API remains V5.0.0 with the same 17 capabilities.

## [1.1.1] - 2026-12-26

- Updated the English and Chinese guides with links to provider profiles, wallet comparisons and onboarding steps.
- Added a Chinese FAQ and expanded the English FAQ with local testing and duplicate settlement examples. The public API remains V5.0.0.

## [1.1.0] - 2026-12-26

### Added

- Added a local mock with OpenAPI and Postman files, four provider-list examples and a repeatable settlement callback exercise for the 1.1.0 guide. The referenced API remains V5.0.0.

### Changed

- Aligned the English and Chinese introductions, company pages and generated catalog with AG GAME 1.3.0's 1,400+ portfolio description. The dated catalog still contains 1,459 entries.
- Expanded the Slots API coverage list to 165 region and currency combinations across 159 currency codes, matching AG GAME website 1.2.2.
- Synced the dated game catalog with AG GAME website 1.2.0: 13 providers and 1,459 catalog entries in the 2026-12-15 snapshot.
- Kept the V5.0.0 catalog at 17 capabilities while replacing two higher-risk exact paths with controlled-path labels.
- Clarified that fund-recovery and merchant-configuration details are supplied only through the controlled implementation package.
- Added validation that prevents either controlled path from returning to public Markdown.

## [1.0.1] - 2026-08-10

### Changed

- Aligned the public guide with the website's explicit boundary between public technical reference material and the complete production protocol.
- Added server-side key handling, timestamp and nonce replay protection, merchant-level authorization, resource limits, idempotency, reconciliation, and redacted logging checks.
- Expanded public-document validation for common credential and token patterns and required security-boundary language.
- Kept the V5.0.0 public surface at 17 endpoints without publishing credentials, production hosts, complete schemas, or account-level configuration.

## [1.0.0] - 2026-08-10

### Added

- Independent `ag-game-api-docs` public Git repository foundation.
- English primary README and Chinese mirror with the official [AG GAME](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=changelog--home) website.
- Public guides for the V5.0.0 API surface, wallet models, integration workflow, reliability and reconciliation, integration acceptance, and frequently asked questions.
- Security, contribution, governance, validation, and publication boundaries.
- Bilingual AG company positioning built around `10 Years. 1 API. 1,200+ Games. More Control.`
- Business overview covering the unified game API, wallet solutions, flexible RTP configuration, records, delivery workflow, and platform value.
- Exact 35-country and region coverage list with global low-latency access and regional project planning.
- Customer-facing copy refinement centered on onboarding, delivery, testing, and platform value.
- Canonical 11-provider directory covering PGSoft, Pragmatic, Evoplay, CP Games, WG Games, JILI, TADA, JDB, FC, BG, and HSD, with README and API navigation.
- Structured JSON and generated Markdown mapping of 1,194 named games across all 11 providers.
- Completed the GitHub-ready company, business, API, provider, and full game-catalog content set.
