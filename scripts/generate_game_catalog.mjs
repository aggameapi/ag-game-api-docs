#!/usr/bin/env node

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const dataPath = path.join(root, "data", "game-catalog.json");
const outputPath = path.join(root, "docs", "game-catalog.md");

const expectedProviderCounts = new Map([
  ["PGSoft", 149],
  ["Pragmatic", 520],
  ["Evoplay", 63],
  ["3 Oaks Gaming", 60],
  ["JILI", 117],
  ["CQ9", 57],
  ["CP Games", 47],
  ["WG Games", 38],
  ["TADA", 93],
  ["JDB", 69],
  ["FC", 47],
  ["BG", 98],
  ["HSD", 101],
]);

function assert(condition, message) {
  if (!condition) {
    throw new Error(message);
  }
}

function escapeCell(value) {
  return value.replaceAll("\\", "\\\\").replaceAll("|", "\\|").replaceAll(/\r?\n/g, " ");
}

function anchorFor(providerName) {
  return providerName.toLowerCase().replaceAll(/[^a-z0-9]+/g, "-").replaceAll(/^-|-$/g, "");
}

function validateCatalog(catalog) {
  assert(catalog.schemaVersion === 1, "Expected schemaVersion 1");
  assert(catalog.catalogDate === "2026-12-15", "Unexpected catalog date");
  assert(catalog.officialWebsite === "https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=data-game-catalog--home", "Unexpected official website");
  assert(Array.isArray(catalog.providers), "providers must be an array");
  assert(catalog.providers.length === expectedProviderCounts.size, "Expected 13 providers");

  let total = 0;
  for (const [index, [expectedName, expectedCount]] of [...expectedProviderCounts].entries()) {
    const provider = catalog.providers[index];
    assert(provider && provider.name === expectedName, `Unexpected provider at position ${index + 1}`);
    assert(Object.keys(provider).sort().join(",") === "games,name", `Unexpected provider keys for ${expectedName}`);
    assert(Array.isArray(provider.games), `${expectedName} games must be an array`);
    assert(provider.games.length === expectedCount, `${expectedName} must contain ${expectedCount} games`);
    for (const [gameIndex, game] of provider.games.entries()) {
      const keys = Object.keys(game).sort().join(",");
      assert(keys === "name" || keys === "name,nameZh", `Unexpected game keys at ${expectedName} #${gameIndex + 1}`);
      assert(typeof game.name === "string" && game.name.length > 0, `Missing game name at ${expectedName} #${gameIndex + 1}`);
      assert(game.nameZh === undefined || (typeof game.nameZh === "string" && game.nameZh.length > 0), `Invalid Chinese game name at ${expectedName} #${gameIndex + 1}`);
    }
    total += provider.games.length;
  }
  assert(total === 1459, `Expected 1,459 game rows, found ${total}`);
  return total;
}

function renderCatalog(catalog, total) {
  const lines = [
    '<a name="complete-ag-slots-api-game-catalog-mapping"></a>',
    "",
    "# Complete AG GAME Slots API game catalog mapping",
    "",
    `This page maps **${total.toLocaleString("en-US")} named catalog entries** across all 13 game providers in the AG GAME Slots API portfolio. Each game is grouped under its provider and includes the available English and Chinese names.`,
    "",
    `**Official website:** [https://aggameapi.com/](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-catalog--home)`,
    "",
    "[Browse games](https://aggameapi.com/en/game-catalog/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-catalog--browse) · [Explore providers](https://aggameapi.com/en/providers/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-catalog--providers)",
    "",
    "> Portfolio: 1,400+ slot games",
    ">",
    `> Mapped catalog entries: ${total.toLocaleString("en-US")}`,
    ">",
    "> Game providers: 13",
    ">",
    `> Catalog date: ${catalog.catalogDate}`,
    "",
    "Last reviewed: 2026-12-17",
    "",
    "## Provider navigation",
    "",
    catalog.providers
      .map((provider) => `[${provider.name} (${provider.games.length})](#${anchorFor(provider.name)})`)
      .join(" · "),
    "",
  ];

  for (const provider of catalog.providers) {
    lines.push(`## ${provider.name}`, "", `**${provider.games.length} mapped games**`, "");
    lines.push("| # | Game name | 中文名称 |", "| ---: | --- | --- |");
    provider.games.forEach((game, index) => {
      lines.push(`| ${index + 1} | ${escapeCell(game.name)} | ${game.nameZh ? escapeCell(game.nameZh) : "—"} |`);
    });
    lines.push("");
  }

  lines.push(
    "## Related resources",
    "",
    "- [Game provider directory](game-providers.md)",
    "- [Public API surface](api-surface.md)",
    "- [AG GAME business and solutions overview](business-overview.md)",
    "- [AG GAME official website](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-catalog--home-2)",
    "- [Official game catalog](https://aggameapi.com/en/game-catalog/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-game-catalog--game-catalog)",
    "",
  );

  return lines.join("\n");
}

const catalog = JSON.parse(fs.readFileSync(dataPath, "utf8"));
const total = validateCatalog(catalog);
const expectedOutput = renderCatalog(catalog, total);

if (process.argv.includes("--check")) {
  const currentOutput = fs.readFileSync(outputPath, "utf8");
  assert(currentOutput === expectedOutput, "docs/game-catalog.md is out of date; run the generator");
  console.log(`Game catalog check passed: ${catalog.providers.length} providers and ${total} mapped games.`);
} else {
  fs.writeFileSync(outputPath, expectedOutput, "utf8");
  console.log(`Generated ${path.relative(root, outputPath)} with ${catalog.providers.length} providers and ${total} mapped games.`);
}
