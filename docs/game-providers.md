<a name="game-providers-available-through-the-ag-slots-api"></a>

# Game providers available through the AG GAME Slots API

The AG GAME Slots API brings 13 game providers into one content-discovery and game-session integration flow. Platform teams can use the provider catalog to organize game selection and browse 1,459 named catalog entries before mapping titles into their delivery plan.

**Official website:** [https://aggameapi.com/](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--home)

[Compare providers](https://aggameapi.com/en/providers/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--providers) · [Browse games by provider](https://aggameapi.com/en/game-catalog/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--game-catalog)

Last reviewed: 2027-01-02

## Complete provider directory

| # | Game provider | Mapped games |
| ---: | --- | ---: |
| 1 | [PGSoft](https://aggameapi.com/en/providers/pgsoft/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--pgsoft) | 149 |
| 2 | [Pragmatic](https://aggameapi.com/en/providers/pragmatic/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--pragmatic) | 520 |
| 3 | [Evoplay](https://aggameapi.com/en/providers/evoplay/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--evoplay) | 63 |
| 4 | [3 Oaks Gaming](https://aggameapi.com/en/providers/3-oaks/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--3-oaks) | 60 |
| 5 | [JILI](https://aggameapi.com/en/providers/jili/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--jili) | 117 |
| 6 | [CQ9](https://aggameapi.com/en/providers/cq9/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--cq9) | 57 |
| 7 | [CP Games](https://aggameapi.com/en/providers/cp-games/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--cp-games) | 47 |
| 8 | [WG Games](https://aggameapi.com/en/providers/wg-games/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--wg-games) | 38 |
| 9 | [TADA](https://aggameapi.com/en/providers/tada/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--tada) | 93 |
| 10 | [JDB](https://aggameapi.com/en/providers/jdb/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--jdb) | 69 |
| 11 | [FC](https://aggameapi.com/en/providers/fc/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--fc) | 47 |
| 12 | [BG](https://aggameapi.com/en/providers/bg/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--bg) | 98 |
| 13 | [HSD](https://aggameapi.com/en/providers/hsd/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--hsd) | 101 |

Browse the complete [provider-to-game catalog mapping](game-catalog.md) or use the structured [game catalog JSON](../data/game-catalog.json).

## How the providers fit into one API

The V5.0.0 game-content flow connects four practical steps:

1. **Provider discovery:** `/game/v5/providers` returns the provider catalog used by the project.
2. **Category discovery:** `/game/v5/categories` organizes game types for navigation and selection.
3. **Game listing:** `/game/v5/games` provides paginated game discovery across the selected providers.
4. **Game-session launch:** `/game/v5/game/url` creates a player session and returns the game launch URL.

This flow gives platform teams one integration model for provider selection, game discovery, and session launch across the 1,400+ game portfolio.

## Provider onboarding workflow

During project onboarding, AG GAME and the platform team:

- select the provider and game scope for the first delivery;
- map game codes, categories, languages, currencies, and launch behavior;
- connect the selected wallet model and session return path;
- validate provider and game discovery in the test environment;
- verify the game-session and record flow before launch readiness.

## Related resources

- [AG GAME business and solutions overview](business-overview.md)
- [Complete game catalog mapping](game-catalog.md)
- [Public API surface](api-surface.md)
- [Slots API integration workflow](integration-workflow.md)
- [AG GAME official website](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--home-2)
- [Official game catalog](https://aggameapi.com/en/game-catalog/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-providers--game-catalog-2)
