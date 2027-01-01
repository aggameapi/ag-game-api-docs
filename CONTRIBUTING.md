# Contributing

Last reviewed: 2026-08-09

This repository is a curated public guide. Contributions should improve a real integration question, correct a verifiable error, or make an existing explanation easier to use.

## Content requirements

- Keep `README.md` as the English primary entry and preserve the matching scope in `README.zh-CN.md`.
- Keep project configuration and future goals in their designated technical records.
- Use reviewed source material for performance, regional support, pricing, and compatibility statements.
- Consolidate similar search themes into one substantial page.
- Use descriptive headings, direct answers, short paragraphs, tables, and checklists where they help the reader.
- Link the official website as [https://aggameapi.com/](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=contributing--home) using its canonical URL.

## Safety and validation

Game catalog updates start in `data/game-catalog.json`. Regenerate the GitHub mapping and verify exact parity with:

```bash
node scripts/generate_game_catalog.mjs
node scripts/generate_game_catalog.mjs --check
```

Read [SECURITY.md](SECURITY.md) before sharing examples or logs. Run:

```bash
python3 scripts/validate_docs.py
git diff --check
```

The remote contribution and issue policy will be finalized before public publication.
