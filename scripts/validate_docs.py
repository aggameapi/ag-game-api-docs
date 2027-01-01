#!/usr/bin/env python3
"""Validate the public Markdown guide without third-party dependencies."""

from __future__ import annotations

import json
from urllib.parse import parse_qs, urlsplit
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OFFICIAL_SITE = "https://aggameapi.com/"

REQUIRED_FILES = {
    ".gitignore",
    "README.md",
    "README.zh-CN.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "data/game-catalog.json",
    "scripts/validate_docs.py",
    "scripts/generate_game_catalog.mjs",
    "examples/README.md",
    "docs/api-surface.md",
    "docs/about-ag.md",
    "docs/about-ag.zh-CN.md",
    "docs/business-overview.md",
    "docs/global-coverage.md",
    "docs/game-providers.md",
    "docs/game-catalog.md",
    "docs/wallet-models.md",
    "docs/local-test-results.md",
    "docs/wallet-callback-acceptance.md",
    "docs/integration-workflow.md",
    "docs/reliability-and-reconciliation.md",
    "docs/integration-checklist.md",
    "docs/faq.md",
    "docs/faq.zh-CN.md",
}

EXAMPLE_FILES = {
    "examples/Providers.java",
    "examples/providers.py",
    "examples/providers.php",
    "examples/providers.mjs",
    "examples/openapi.json",
    "examples/postman.json",
    "examples/mock.py",
    "examples/test_examples.py",
}
REQUIRED_FILES.update(EXAMPLE_FILES)

PUBLIC_MARKDOWN = {
    "README.md",
    "README.zh-CN.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "examples/README.md",
    "docs/api-surface.md",
    "docs/about-ag.md",
    "docs/about-ag.zh-CN.md",
    "docs/business-overview.md",
    "docs/global-coverage.md",
    "docs/game-providers.md",
    "docs/game-catalog.md",
    "docs/wallet-models.md",
    "docs/local-test-results.md",
    "docs/wallet-callback-acceptance.md",
    "docs/integration-workflow.md",
    "docs/reliability-and-reconciliation.md",
    "docs/integration-checklist.md",
    "docs/faq.md",
    "docs/faq.zh-CN.md",
}

SAFETY_PATTERNS = {
    "hidden SEO markup": re.compile(
        r"(?:meta\s+name=[\"']keywords|display\s*:\s*none|visibility\s*:\s*hidden)",
        re.IGNORECASE,
    ),
    "credential-like assignment": re.compile(
        r"(?:api[_-]?key|secret|private[_-]?key|access[_-]?token)\s*[:=]\s*[\"']?[A-Za-z0-9+/=_-]{12,}",
        re.IGNORECASE,
    ),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{20,}\b"),
    "Stripe secret key": re.compile(r"\bsk_(?:live|test)_[A-Za-z0-9]{16,}\b"),
    "JWT": re.compile(r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b"),
    "private key": re.compile(r"BEGIN (?:RSA |OPENSSH )?PRIVATE KEY"),
}

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

EXPECTED_COUNTRIES = [
    "Brazil",
    "United Kingdom",
    "Denmark",
    "Germany",
    "Spain",
    "Finland",
    "France",
    "Indonesia",
    "Italy",
    "Netherlands",
    "Norway",
    "Poland",
    "Portugal",
    "Turkey",
    "Vietnam",
    "Myanmar",
    "Singapore",
    "Nigeria",
    "United States",
    "India",
    "Pakistan",
    "Colombia",
    "Bangladesh",
    "Mexico",
    "Philippines",
    "Chile",
    "Kenya",
    "Argentina",
    "South Africa",
    "Malaysia",
    "Australia",
    "Japan",
    "Sri Lanka",
    "Peru",
    "Egypt",
]

EXPECTED_PROVIDER_COUNTS = {
    "PGSoft": 149,
    "Pragmatic": 520,
    "Evoplay": 63,
    "3 Oaks Gaming": 60,
    "JILI": 117,
    "CQ9": 57,
    "CP Games": 47,
    "WG Games": 38,
    "TADA": 93,
    "JDB": 69,
    "FC": 47,
    "BG": 98,
    "HSD": 101,
}

EXPECTED_PROVIDERS = list(EXPECTED_PROVIDER_COUNTS)

PROVIDER_LINE = "PGSoft · Pragmatic · Evoplay · 3 Oaks Gaming · JILI · CQ9 · CP Games · WG Games · TADA · JDB · FC · BG · HSD"
CONTROLLED_PUBLIC_PATHS = (
    "/game/v5/cash/" "force/withdraw/all",
    "/game/v5/" "merchant/info",
)
CONTROLLED_PATH_LABELS = (
    "{CONTROLLED-PATH:FUND-RECOVERY}",
    "{CONTROLLED-PATH:MERCHANT-CONFIGURATION}",
)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def validate_markdown(path: Path, errors: list[str]) -> None:
    relative = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        fail(errors, f"{relative}: missing final newline")
    for line_number, line in enumerate(text.splitlines(), start=1):
        if line.rstrip() != line and not line.endswith("  "):
            fail(errors, f"{relative}:{line_number}: trailing whitespace")
    h1_count = sum(1 for line in text.splitlines() if line.startswith("# "))
    if h1_count != 1:
        fail(errors, f"{relative}: expected exactly one H1, found {h1_count}")

    for target in LINK_RE.findall(text):
        clean_target = target.strip().split("#", 1)[0]
        if not clean_target or clean_target.startswith(("http://", "https://", "mailto:")):
            continue
        candidate = (path.parent / clean_target).resolve()
        if ROOT not in candidate.parents and candidate != ROOT:
            fail(errors, f"{relative}: link escapes repository: {target}")
        elif not candidate.exists():
            fail(errors, f"{relative}: unresolved local link: {target}")

    if relative in PUBLIC_MARKDOWN:
        for label, pattern in SAFETY_PATTERNS.items():
            if pattern.search(text):
                fail(errors, f"{relative}: matched {label}")
        for controlled_path in CONTROLLED_PUBLIC_PATHS:
            if controlled_path in text:
                fail(errors, f"{relative}: exposes a controlled API path")


def validate_examples(errors: list[str]) -> None:
    for relative in sorted(EXAMPLE_FILES):
        text = (ROOT / relative).read_text(encoding="utf-8")
        for label, pattern in SAFETY_PATTERNS.items():
            if pattern.search(text):
                fail(errors, f"{relative}: matched {label}")
        if any(path in text for path in CONTROLLED_PUBLIC_PATHS):
            fail(errors, f"{relative}: exposes a controlled API path")

    spec = json.loads((ROOT / "examples/openapi.json").read_text(encoding="utf-8"))
    collection = json.loads((ROOT / "examples/postman.json").read_text(encoding="utf-8"))
    host = "http://127.0.0.1:48765"
    paths = ["/game/v5/providers", "/wallet/win"]
    if spec["servers"] != [{"url": host}] or set(spec["paths"]) != set(paths):
        fail(errors, "examples/openapi.json: expected only local exercise routes")
    requests = [item["request"] for item in collection["item"]]
    if [r["url"] for r in requests] != [host + p for p in paths for _ in range(2)]:
        fail(errors, "examples/postman.json: expected only local exercise requests")
    if any(r["method"] != "POST" for r in requests):
        fail(errors, "examples/postman.json: unexpected method")


def main() -> int:
    errors: list[str] = []

    for relative in sorted(REQUIRED_FILES):
        if not (ROOT / relative).is_file():
            fail(errors, f"missing required file: {relative}")

    if errors:
        print("\n".join(errors))
        return 1
    validate_examples(errors)
    placements = set()
    for relative in sorted(PUBLIC_MARKDOWN | {"examples/openapi.json", "data/game-catalog.json"}):
        text = (ROOT / relative).read_text(encoding="utf-8")
        prefix = re.sub(r"[/.]", "-", relative.rsplit(".", 1)[0].lower()) + "--"
        for link in re.findall(r'(?:\]\(|")' + re.escape(OFFICIAL_SITE) + r'[^)"\s]*', text):
            params = parse_qs(urlsplit(link[link.index("https:"):]).query)
            code = params.pop("utm_content", [""])[0]
            if (params != {"utm_source": ["github"], "utm_medium": ["referral"], "utm_campaign": ["ag-game-api-docs"]}
                    or not code.startswith(prefix) or code in placements or not re.fullmatch(r"[a-z0-9-]{1,64}", code)):
                fail(errors, f"{relative}: missing, duplicate or invalid website placement {code}")
            placements.add(code)
    for relative in PUBLIC_MARKDOWN - {"CHANGELOG.md"}:
        current = (ROOT / relative).read_text(encoding="utf-8")
        if re.search(r"(?:1,?200\+|1,?458 (?:entries|games)|35[- ]countr|35 个国家)", current, re.I):
            fail(errors, f"{relative}: outdated public catalog or coverage")
        if re.search(r"\bAG (?:Slots API|Game API|Game Open Platform|GAME GAME)\b", current):
            fail(errors, f"{relative}: inconsistent AG GAME name")

    # Keep previously published section links working when a brand heading changes.
    anchors = {
        "README.md": ["about-ag"],
        "README.zh-CN.md": ["关于-ag"],
        "docs/about-ag.md": ["about-ag", "what-ag-provides", "who-ag-works-with"],
        "docs/about-ag.zh-CN.md": ["关于-ag", "ag-提供什么"],
        "docs/business-overview.md": ["ag-business-and-solutions-overview", "how-an-ag-project-progresses"],
        "docs/game-catalog.md": ["complete-ag-slots-api-game-catalog-mapping"],
        "docs/game-providers.md": ["game-providers-available-through-the-ag-slots-api"],
        "docs/faq.md": ["free-testing"],
        "docs/faq.zh-CN.md": ["free-testing"],
    }
    for relative, names in anchors.items():
        text = (ROOT / relative).read_text(encoding="utf-8")
        for name in names:
            if text.count(f'<a name="{name}"></a>') != 1:
                fail(errors, f"{relative}: missing or duplicate anchor #{name}")

    markdown_files = sorted(
        ROOT / relative for relative in REQUIRED_FILES if relative.endswith(".md")
    )
    for path in markdown_files:
        validate_markdown(path, errors)

    for relative in ("README.md", "README.zh-CN.md"):
        path = ROOT / relative
        if path.is_file():
            text = path.read_text(encoding="utf-8")
            if OFFICIAL_SITE not in text:
                fail(errors, f"{relative}: missing official website")
            if "(https://github.com/aggameapi)" not in text:
                fail(errors, f"{relative}: missing official GitHub profile")
            if "AG GAME Slots API V5.0.0" not in text:
                fail(errors, f"{relative}: missing public API baseline")
            if "2026-12-28" not in text:
                fail(errors, f"{relative}: missing review date")

    exact_copy = {
        "README.md": [
            "10 Years. 1 API. 1,400+ Games. More Control.",
            "Flexible API solutions built for slot platforms worldwide.",
            "flexible RTP configuration",
            "165 region and currency combinations",
            "global low-latency access",
            PROVIDER_LINE,
            "1,459-entry game catalog mapping",
            "159 currency codes",
            "2026-12-15",
            "examples/README.md",
        ],
        "README.zh-CN.md": [
            "十年打磨，致力于为全球Slot平台提供更高效、灵活的API解决方案。",
            "RTP 灵活可调",
            "165 个地区与币种组合",
            "全球低延迟访问",
            PROVIDER_LINE,
            "1,459 条游戏名称映射",
            "1,400+",
            "159 种币种代码",
            "2026-12-15",
            "examples/README.md",
        ],
        "docs/about-ag.md": [
            "10 Years. 1 API. 1,400+ Games. More Control.",
            "Flexible API solutions built for slot platforms worldwide.",
            "RTP configuration is managed at project level",
        ],
        "docs/about-ag.zh-CN.md": [
            "十年打磨，致力于为全球Slot平台提供更高效、灵活的API解决方案。",
            "RTP 配置采用项目级管理方式",
        ],
    }
    for relative, required_phrases in exact_copy.items():
        path = ROOT / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for phrase in required_phrases:
            if phrase not in text:
                fail(errors, f"{relative}: missing required positioning: {phrase}")

    api_surface = ROOT / "docs/api-surface.md"
    if api_surface.is_file():
        text = api_surface.read_text(encoding="utf-8")
        endpoint_rows = len(re.findall(r"^\| `POST` \|", text, re.MULTILINE))
        if endpoint_rows != 17:
            fail(errors, f"docs/api-surface.md: expected 17 endpoint rows, found {endpoint_rows}")
        for controlled_label in CONTROLLED_PATH_LABELS:
            if text.count(controlled_label) != 1:
                fail(errors, f"docs/api-surface.md: expected one {controlled_label} row")

    security_contract = {
        "README.md": [
            "not the complete production protocol",
            "timestamp and nonce replay protection",
            "merchant-level authorization",
        ],
        "README.zh-CN.md": [
            "不等于完整生产协议",
            "时间戳与 nonce 防重放",
            "商户级授权",
        ],
        "docs/api-surface.md": [
            "Public reference boundary",
            "Approved endpoint paths and the HMAC algorithm",
            "contains no usable credentials",
            "their exact paths are supplied only in the controlled implementation package",
        ],
        "docs/reliability-and-reconciliation.md": [
            "Confirm replay, authorization, and resource controls",
            "nonce uniqueness",
            "rate, concurrency, pagination, and transaction-value limits",
            "complete transaction payloads",
        ],
        "docs/integration-checklist.md": [
            "accepted timestamp skew",
            "Merchant-level authorization",
            "transaction-value limits",
            "reused nonces",
        ],
        "docs/faq.zh-CN.md": [
            "不等于完整生产协议",
            "完整签名",
            "免费验证技术接入和游戏体验",
            "生产开通需要单独审批",
            "商户级授权",
        ],
        "docs/faq.md": [
            "Is it unsafe to publish approved endpoint paths and the HMAC algorithm?",
            "not the complete production protocol",
            "full signatures",
            "free testing of the integration and game experience",
            "Production access requires separate approval",
        ],
        "SECURITY.md": [
            "Public reference and production boundary",
            "Signing keys belong only in the designated server-side secret store",
            "This repository does not claim that a server has already enabled those controls",
        ],
    }
    for relative, required_phrases in security_contract.items():
        text = (ROOT / relative).read_text(encoding="utf-8")
        for phrase in required_phrases:
            if phrase not in text:
                fail(errors, f"{relative}: missing public security boundary: {phrase}")
        if "sourceHash" in text or re.search(
            r"Documentation baseline|文档基线|linha de base", text, re.IGNORECASE
        ):
            fail(errors, f"{relative}: exposes an internal documentation baseline")
        if re.search(r"(?<!/game/v5)/cash/(?:deposit|withdraw)", text):
            fail(errors, f"{relative}: contains a shortened wallet path")

    global_coverage = ROOT / "docs/global-coverage.md"
    if global_coverage.is_file():
        text = global_coverage.read_text(encoding="utf-8")
        rows = re.findall(
            r"^\| (\d+) \| ([^|]+?) \| [^|]+? \| `([A-Z]{2,3}_[A-Z]{3})` \|$",
            text,
            re.MULTILINE,
        )
        numbers = [int(number) for number, _, _ in rows]
        countries = [country for _, country, _ in rows]
        codes = [code for _, _, code in rows]
        if numbers != list(range(1, 166)) or len(set(codes)) != 165:
            fail(errors, "docs/global-coverage.md: expected 165 numbered, unique currency codes")
        if len({code.split("_")[1] for code in codes}) != 159:
            fail(errors, "docs/global-coverage.md: expected 159 distinct currencies")
        if countries[:len(EXPECTED_COUNTRIES)] != EXPECTED_COUNTRIES:
            fail(errors, "docs/global-coverage.md: initial region entries or their order changed")

    game_providers = ROOT / "docs/game-providers.md"
    if game_providers.is_file():
        text = game_providers.read_text(encoding="utf-8")
        rows = re.findall(r"^\| (\d+) \| ([^|]+?) \| (\d+) \|$", text, re.MULTILINE)
        numbers = [int(number) for number, _, _ in rows]
        providers = []
        for _, link, _ in rows:
            match = re.fullmatch(r"\[([^]]+)\]\(https://aggameapi\.com/en/providers/([a-z0-9-]+)/\?[^)]+\)", link)
            if not match:
                fail(errors, f"docs/game-providers.md: invalid profile link: {link}")
                continue
            name, slug = match.groups()
            expected_slug = "3-oaks" if name == "3 Oaks Gaming" else name.lower().replace(" ", "-")
            if slug != expected_slug:
                fail(errors, f"docs/game-providers.md: wrong profile for {name}")
            providers.append(name)
        counts = [int(count) for _, _, count in rows]
        if numbers != list(range(1, 14)):
            fail(errors, "docs/game-providers.md: provider numbering must be exactly 1-13")
        if providers != EXPECTED_PROVIDERS:
            fail(errors, "docs/game-providers.md: provider list differs from the confirmed 13-provider set")
        if counts != [EXPECTED_PROVIDER_COUNTS[provider] for provider in EXPECTED_PROVIDERS]:
            fail(errors, "docs/game-providers.md: provider counts differ from the catalog")

    game_catalog_data = ROOT / "data/game-catalog.json"
    if game_catalog_data.is_file():
        catalog = json.loads(game_catalog_data.read_text(encoding="utf-8"))
        if set(catalog) != {"schemaVersion", "catalogDate", "officialWebsite", "providers"}:
            fail(errors, "data/game-catalog.json: unexpected top-level keys")
        if catalog.get("schemaVersion") != 1:
            fail(errors, "data/game-catalog.json: expected schemaVersion 1")
        if catalog.get("catalogDate") != "2026-12-15":
            fail(errors, "data/game-catalog.json: unexpected catalog date")
        if catalog.get("officialWebsite") != "https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=data-game-catalog--home":
            fail(errors, "data/game-catalog.json: unexpected official website")
        providers = catalog.get("providers", [])
        provider_names = [provider.get("name") for provider in providers]
        if provider_names != EXPECTED_PROVIDERS:
            fail(errors, "data/game-catalog.json: provider order differs from confirmed set")
        total_games = 0
        missing_chinese = 0
        for provider in providers:
            provider_name = provider.get("name")
            if set(provider) != {"name", "games"}:
                fail(errors, f"data/game-catalog.json: unexpected provider keys for {provider_name}")
            games = provider.get("games", [])
            expected_count = EXPECTED_PROVIDER_COUNTS.get(provider_name)
            if len(games) != expected_count:
                fail(errors, f"data/game-catalog.json: {provider_name} expected {expected_count} games, found {len(games)}")
            for index, game in enumerate(games, start=1):
                if set(game) not in ({"name"}, {"name", "nameZh"}):
                    fail(errors, f"data/game-catalog.json: unexpected game keys at {provider_name} #{index}")
                if not isinstance(game.get("name"), str) or not game["name"]:
                    fail(errors, f"data/game-catalog.json: missing English name at {provider_name} #{index}")
                if "nameZh" not in game:
                    missing_chinese += 1
                elif not isinstance(game["nameZh"], str) or not game["nameZh"]:
                    fail(errors, f"data/game-catalog.json: invalid Chinese name at {provider_name} #{index}")
            total_games += len(games)
        if total_games != 1459:
            fail(errors, f"data/game-catalog.json: expected 1,459 games, found {total_games}")
        if missing_chinese != 244:
            fail(errors, f"data/game-catalog.json: expected 244 English-only games, found {missing_chinese}")

        generator = subprocess.run(
            ["node", "scripts/generate_game_catalog.mjs", "--check"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        if generator.returncode != 0:
            fail(errors, f"game catalog generator check failed: {generator.stderr.strip() or generator.stdout.strip()}")

    for relative in ("docs/business-overview.md", "docs/api-surface.md"):
        path = ROOT / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        missing = [provider for provider in EXPECTED_PROVIDERS if provider not in text]
        if missing:
            fail(errors, f"{relative}: missing providers: {missing}")

    gitignore = ROOT / ".gitignore"
    if gitignore.is_file():
        ignored_governance = {
            "/.agents/",
            "/AGENTS.md",
            "/PROJECT.md",
            "/catalog-info.yaml",
            "/docs/decisions/",
        }
        rules = set(gitignore.read_text(encoding="utf-8").splitlines())
        missing_rules = sorted(ignored_governance - rules)
        if missing_rules:
            fail(errors, f".gitignore: missing local-governance rules: {missing_rules}")

    security = ROOT / "SECURITY.md"
    if security.is_file():
        text = security.read_text(encoding="utf-8")
        for phrase in ("API keys", "player identifiers", "transaction records"):
            if phrase not in text:
                fail(errors, f"SECURITY.md: missing security guidance: {phrase}")

    if errors:
        print("Documentation validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Documentation validation passed: {len(markdown_files)} public Markdown files, "
        "13 providers, 1,459 mapped games, 17 public endpoint rows, all required links and safety guards valid."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
