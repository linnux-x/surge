"""Canonical upstream source definitions for surge rule generation.

This is the single source of truth for all upstream URLs and their
mapping to ruleset files.  Both `check_upstream_updates.py` and
`generate_rules.py` import from here — when you add or remove an
upstream source, edit only this file.

Exported symbols:
    BASE_URIS          — dict of reusable base URLs
    RULE_SPECS         — {ruleset_name: (display_name, [(label, url, fmt)])}
    SOURCE_URL_MAP     — {url: [ruleset_name, ...]}
    OVERLAP_DEPENDENTS — rulesets that trigger Global.list re-pruning
    ALL_RULESETS       — set of all ruleset filenames
"""

from __future__ import annotations

from collections.abc import Iterable

# ── Reusable base URIs ────────────────────────────────────────────────────

BASE_URIS = {
    "BM7": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Surge",
    "SUKKA": "https://ruleset.skk.moe/List",
    "SUKKA_SOURCE": "https://raw.githubusercontent.com/SukkaW/Surge/master/Source",
    # Rabbit-Spec is intentionally retained. It provides useful AIGC/China
    # coverage and the repo workflow credits Rabbit-Spec design ideas. Do not
    # remove it during source-pruning unless a manual full-generation audit
    # finds a concrete replacement with equal or better coverage.
    "RABBIT": "https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/Rules",
    "CHUA": "https://raw.githubusercontent.com/ConnersHua/RuleGo/master/Surge/Ruleset/Extra",
    "ROC301": "https://raw.githubusercontent.com/RocM301/Apple-Rule/refs/heads/main",
}

BM7 = BASE_URIS["BM7"]
SUKKA = BASE_URIS["SUKKA"]
SUKKA_SOURCE = BASE_URIS["SUKKA_SOURCE"]
RABBIT = BASE_URIS["RABBIT"]
CHUA = BASE_URIS["CHUA"]
ROC301 = BASE_URIS["ROC301"]

# Official Sukka build output; the same response supplies both geographic views.
SPEEDTEST_SERVERS = "https://raw.githubusercontent.com/SukkaLab/speedtest-net-servers-dist/master/servers.json"
SPEEDTEST_CN_CSV = "https://raw.githubusercontent.com/spiritLHLS/speedtest.cn-CN-ID/main/CN.csv"
CHATGPT_VOICE_PREFIXES = "https://openai.com/chatgpt-voice.json"

# ── Canonical source list ─────────────────────────────────────────────────
# Each entry: (source_label, source_url, target_ruleset, format_or_None)
# format: "domainset" | "cidr" | "chatgpt-voice-json" | "chatgpt-voice-ip-json" | "speedtest-json-cn" | "speedtest-json-international" | "speedtest-cn-csv" | None

_SOURCES: list[tuple[str, str, str, str | None]] = [
    # Apple_AI.list
    ("RocM301 Apple-AI", f"{ROC301}/Apple-AI.list", "Apple_AI.list", None),
    # AI.list
    ("SukkaW AI", f"{SUKKA}/non_ip/ai.conf", "AI.list", None),
    ("Rabbit-Spec AIGC", f"{RABBIT}/AIGC.list", "AI.list", None),
    ("ConnersHua AI", f"{CHUA}/AI.list", "AI.list", None),
    # AI_Voice_IP.list（由原 AI.list 中的 UDP:3478 AND 规则拆分，配合 AND+RULE-SET 使用）
    ("OpenAI ChatGPT Voice", CHATGPT_VOICE_PREFIXES, "AI_Voice_IP.list", "chatgpt-voice-ip-json"),
    # Apple.list
    ("blackmatrix7 Apple", f"{BM7}/Apple/Apple_All_No_Resolve.list", "Apple.list", None),
    # Apple_CN.list
    ("SukkaW Apple CN", f"{SUKKA}/non_ip/apple_cn.conf", "Apple_CN.list", None),
    ("SukkaW Apple CDN", f"{SUKKA}/domainset/apple_cdn.conf", "Apple_CN.list", "domainset"),
    # CDN.list
    ("SukkaW CDN", f"{SUKKA}/non_ip/cdn.conf", "CDN.list", None),
    # Download.list: keep the source fragment until expanded S3 coverage is reviewed.
    ("SukkaW Download", f"{SUKKA_SOURCE}/domainset/download.conf", "Download.list", "domainset"),
    ("SukkaW Game Download", f"{SUKKA}/domainset/game-download.conf", "Download.list", "domainset"),
    # China.list
    ("SukkaW Domestic", f"{SUKKA}/non_ip/domestic.conf", "China.list", None),
    ("blackmatrix7 ChinaMaxNoIP Domain", f"{BM7}/ChinaMaxNoIP/ChinaMaxNoIP_Domain.list", "China.list", "domainset"),
    # Rabbit-Spec switched China.list to bare domain-set lines on 2026-11-01.
    ("Rabbit-Spec China", f"{RABBIT}/China.list", "China.list", "domainset"),
    # China_IP.list
    # Single source since 2026-11-02: Rabbit-Spec ChinaCIDR was identical to it,
    # and blackmatrix7 ChinaIPs only added ~13M addresses (mostly 43.0.0.0/10 and
    # 8.x cloud ranges, including overseas regions) absent from both
    # gaoyifan/china-operator-ip and misakaio/chnroutes2, which routed them DIRECT.
    ("Loyalsoldier China CIDR", "https://raw.githubusercontent.com/Loyalsoldier/surge-rules/release/ruleset/cncidr.txt", "China_IP.list", None),
    # ChinaMedia.list
    ("blackmatrix7 ChinaMedia", f"{BM7}/ChinaMedia/ChinaMedia.list", "ChinaMedia.list", None),
    # Disney.list
    ("blackmatrix7 Disney", f"{BM7}/Disney/Disney.list", "Disney.list", None),
    # Game.list
    ("blackmatrix7 Game", f"{BM7}/Game/Game.list", "Game.list", None),
    # Global.list
    ("blackmatrix7 Global", f"{BM7}/Global/Global_All_No_Resolve.list", "Global.list", None),
    # GlobalMedia.list
    ("blackmatrix7 GlobalMedia", f"{BM7}/GlobalMedia/GlobalMedia_All_No_Resolve.list", "GlobalMedia.list", None),
    # Sukka's all-region stream.conf makes GlobalMedia the superset of every
    # streaming service; dedicated and regional rulesets match first.
    ("SukkaW Stream", f"{SUKKA}/non_ip/stream.conf", "GlobalMedia.list", None),
    # Google.list
    ("blackmatrix7 Google", f"{BM7}/Google/Google.list", "Google.list", None),
    # Microsoft.list
    ("blackmatrix7 Microsoft", f"{BM7}/Microsoft/Microsoft.list", "Microsoft.list", None),
    # Microsoft_CDN.list
    ("SukkaW Microsoft CDN", f"{SUKKA}/non_ip/microsoft_cdn.conf", "Microsoft_CDN.list", None),
    # Netflix.list
    ("blackmatrix7 Netflix", f"{BM7}/Netflix/Netflix.list", "Netflix.list", None),
    # PayPal.list
    ("blackmatrix7 PayPal", f"{BM7}/PayPal/PayPal.list", "PayPal.list", None),
    # SocialMedia.list
    ("blackmatrix7 Discord", f"{BM7}/Discord/Discord.list", "SocialMedia.list", None),
    ("blackmatrix7 Facebook", f"{BM7}/Facebook/Facebook.list", "SocialMedia.list", None),
    ("blackmatrix7 Instagram", f"{BM7}/Instagram/Instagram.list", "SocialMedia.list", None),
    ("blackmatrix7 Twitter", f"{BM7}/Twitter/Twitter.list", "SocialMedia.list", None),
    # Speedtest.list: keep the source fragment until added mainland endpoints are classified.
    ("SukkaW Speedtest", f"{SUKKA_SOURCE}/domainset/speedtest.conf", "Speedtest.list", "domainset"),
    ("SukkaW Speedtest Servers International", SPEEDTEST_SERVERS, "Speedtest.list", "speedtest-json-international"),
    ("SukkaW Speedtest Servers China", SPEEDTEST_SERVERS, "Speedtest_China.list", "speedtest-json-cn"),
    ("spiritLHLS Speedtest.cn China", SPEEDTEST_CN_CSV, "Speedtest_China.list", "speedtest-cn-csv"),
    # HKMedia/TW/JP/US.list: Sukka regional streaming. Services available
    # worldwide (YouTube, Netflix, Disney+, Spotify...) exist only in Sukka's
    # all-region stream.conf, so they stay in their dedicated rulesets.
    ("SukkaW Stream HK", f"{SUKKA}/non_ip/stream_hk.conf", "HKMedia.list", None),
    ("SukkaW Stream TW", f"{SUKKA}/non_ip/stream_tw.conf", "TWMedia.list", None),
    ("SukkaW Stream JP", f"{SUKKA}/non_ip/stream_jp.conf", "JPMedia.list", None),
    ("SukkaW Stream US", f"{SUKKA}/non_ip/stream_us.conf", "USMedia.list", None),
    # Spotify.list
    ("blackmatrix7 Spotify", f"{BM7}/Spotify/Spotify.list", "Spotify.list", None),
    # Telegram.list
    ("blackmatrix7 Telegram", f"{BM7}/Telegram/Telegram.list", "Telegram.list", None),
    ("Telegram Official CIDR", "https://core.telegram.org/resources/cidr.txt", "Telegram.list", "cidr"),
    # SukkaW ip/telegram.conf removed 2026-10-30: fully covered by the official
    # CIDR since the 2026-09-07 audit; under fail-closed generation it only
    # added a failure point.
    # TikTok.list
    ("blackmatrix7 TikTok", f"{BM7}/TikTok/TikTok.list", "TikTok.list", None),
    # WeChat.list
    ("blackmatrix7 WeChat", f"{BM7}/WeChat/WeChat.list", "WeChat.list", None),
    # YouTube.list
    ("blackmatrix7 YouTube", f"{BM7}/YouTube/YouTube.list", "YouTube.list", None),
]

# ── Derived views (auto-generated from _SOURCES) ──────────────────────────

# SOURCE_URL_MAP: url → [ruleset_name, ...]  (for check_upstream_updates.py)
SOURCE_URL_MAP: dict[str, list[str]] = {}
for _label, _url, _rs, _fmt in _SOURCES:
    SOURCE_URL_MAP.setdefault(_url, []).append(_rs)

# RULE_SPECS: ruleset_name → (display_name, [(label, url, fmt), ...])
# (for generate_rules.py)
RULE_SPECS: dict[str, tuple[str, list[tuple[str, str, str | None]]]] = {}
for _label, _url, _rs, _fmt in _SOURCES:
    if _rs not in RULE_SPECS:
        display_name = _rs.replace(".list", "")
        RULE_SPECS[_rs] = (display_name, [])
    RULE_SPECS[_rs][1].append((_label, _url, _fmt))

# Manual-only rulesets: no upstream; content comes entirely from Rule/Manual/<name>.txt.
# AdBlock.list is a deliberately small, hand-curated reject list (2026-11-08) —
# broad upstream reject lists were disabled because they broke apps too often.
MANUAL_ONLY_RULESETS: tuple[str, ...] = (
    "AdBlock.list", "Claude.list", "AppleMedia.list", "InternationalMedia.list", "Binance.list",
)
for _rs in MANUAL_ONLY_RULESETS:
    RULE_SPECS.setdefault(_rs, (_rs.replace(".list", ""), []))

# ALL_RULESETS: set of all ruleset filenames
ALL_RULESETS: set[str] = set(RULE_SPECS.keys())

# Exact-text overlap pruning is intentionally narrower than regeneration.
# Apple_CN triggers a Global rebuild for historical compatibility, but must not
# be added to the prune set without a separate routing-policy review.
# Binance is opt-in, so existing Global coverage must remain available.
GLOBAL_OVERLAP_RULESETS: tuple[str, ...] = (
    "WeChat.list", "Speedtest_China.list", "Speedtest.list", "Apple_AI.list", "AppleMedia.list",
    "Claude.list", "AI.list", "Apple.list",
    "Microsoft_CDN.list", "Microsoft.list", "Telegram.list", "Download.list",
    "Game.list", "YouTube.list", "TikTok.list", "SocialMedia.list",
    "PayPal.list", "Google.list", "Netflix.list", "Disney.list",
    "InternationalMedia.list", "HKMedia.list", "TWMedia.list", "JPMedia.list", "USMedia.list",
    "ChinaMedia.list", "Spotify.list", "GlobalMedia.list", "CDN.list",
)
GLOBAL_REBUILD_ONLY_RULESETS: frozenset[str] = frozenset({"Apple_CN.list"})
OVERLAP_DEPENDENTS: set[str] = set(GLOBAL_OVERLAP_RULESETS) | GLOBAL_REBUILD_ONLY_RULESETS


def expand_ruleset_dependencies(rulesets: Iterable[str]) -> set[str]:
    """Return a new selection including Global when a contributing file changes.

    Does not validate names: the generator CLI validates input first, while the
    checker constructs its selection exclusively from SOURCE_URL_MAP.
    """
    selected = set(rulesets)
    if selected & OVERLAP_DEPENDENTS:
        selected.add("Global.list")
    return selected


# Sanity check at import time: every overlap dependent must be a known ruleset
_missing = OVERLAP_DEPENDENTS - ALL_RULESETS
if _missing:
    raise SystemExit(
        f"OVERLAP_DEPENDENTS references unknown rulesets: {sorted(_missing)}"
    )

# Entry-point review scope. These paths allow
# the offline audit to compare source fragments with published build artifacts.
SUKKA_ENTRYPOINT_PATHS = {
    "SukkaW AI": "non_ip/ai.conf",
    "SukkaW CDN": "non_ip/cdn.conf",
    "SukkaW Download": "domainset/download.conf",
    "SukkaW Game Download": "domainset/game-download.conf",
    "SukkaW Speedtest": "domainset/speedtest.conf",
}
