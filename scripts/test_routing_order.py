#!/usr/bin/env python3
"""Simulate Surge first-match routing order and validate against expected results.

Loads Rule/*.list files and tests/expected-routing.csv, then checks that
each domain routes to the expected ruleset in Surge's first-match order.

The routing order is read from Conf/Linnux.conf (or a hardcoded fallback).
Uses only the Python standard library.
"""
from __future__ import annotations

import csv
import ipaddress
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

from rule_validator import DOMAIN_PORT_RULE_RE, DOMAIN_SUFFIX_EXCEPTION_RE, UDP_MEDIA_RULE_RE

ROOT = Path(__file__).resolve().parents[1]
RULE_DIR = ROOT / "Rule"
CONF_FILE = ROOT / "Conf" / "Linnux.conf"
TEST_CSV = ROOT / "tests" / "expected-routing.csv"

# ── Routing order ──────────────────────────────────────────────────────

# Fallback order (matches Conf/Linnux.conf [Rule] section)
FALLBACK_ORDER: list[tuple[str, str]] = [
    ("AdBlock.list", "REJECT"),
    ("WeChat.list", "WeChat"),
    ("Speedtest_China.list", "DIRECT"),
    ("Speedtest.list", "Speedtest"),
    ("Apple_AI.list", "Apple_AI"),
    ("AppleMedia.list", "GlobalMedia"),
    ("CONF-INLINE", "Apple", "DOMAIN", "courier-push-apple.com.akadns.net"),
    ("CONF-INLINE", "Apple", "DOMAIN", "push-apple.com.akadns.net"),
    ("Apple_CN.list", "DIRECT"),
    ("Apple.list", "Apple"),
    ("Microsoft_CDN.list", "DIRECT"),
    ("Download.list", "Download"),
    ("Claude.list", "Claude"),
    ("AI.list", "AI"),
    ("AI_Voice_IP.list", "AI", "UDP", 3478),
    ("Game.list", "Game"),
    ("Microsoft.list", "Microsoft"),
    ("Telegram.list", "Telegram"),
    ("YouTube.list", "YouTube"),
    ("TikTok.list", "TikTok"),
    ("SocialMedia.list", "SocialMedia"),
    ("PayPal.list", "PayPal"),
    ("Google.list", "Google"),
    ("Netflix.list", "Netflix"),
    ("Disney.list", "Disney"),
    ("InternationalMedia.list", "GlobalMedia"),
    ("HKMedia.list", "HKMedia"),
    ("TWMedia.list", "TWMedia"),
    ("JPMedia.list", "JPMedia"),
    ("USMedia.list", "USMedia"),
    ("ChinaMedia.list", "ChinaMedia"),
    ("Spotify.list", "Spotify"),
    ("GlobalMedia.list", "GlobalMedia"),
    ("CDN.list", "CDN"),
    ("Global.list", "Global"),
    ("China.list", "DIRECT"),
    ("LAN", "DIRECT"),
    ("China_IP.list", "DIRECT"),
    ("FINAL", "Global"),
]


def load_ruleset(path: Path) -> set[str]:
    """Load non-comment rules, preserving case-sensitive URL patterns."""
    raw_rules: set[str] = set()
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        raw_rules.add(line if line.startswith("URL-REGEX,") else line.lower())
    return raw_rules


def match_domain(domain: str, rules: set[str], *, url: str | None = None,
                 port: int = 443, protocol: str = "TCP") -> bool:
    """Check if a destination matches any rule in a ruleset.

    Implements Surge's matching logic:
    - DOMAIN: exact match
    - DOMAIN-SUFFIX: domain equals or ends with .suffix
    - DOMAIN-KEYWORD: keyword appears anywhere in domain
    - DOMAIN-WILDCARD: wildcard match (basic * support)
    - IP-CIDR/IP-CIDR6: literal address membership (no DNS lookup)
    - URL-REGEX: match the full URL when explicitly supplied
    - AND: match a domain and port, a suffix with a domain or suffix exception, or a scoped UDP CIDR
    """
    domain_lower = domain.lower().rstrip(".")
    try:
        address = ipaddress.ip_address(domain_lower)
    except ValueError:
        address = None

    for rule in rules:
        if rule.upper().startswith("URL-REGEX,"):
            parts = ["URL-REGEX", rule.split(",", 1)[1].strip()]
        else:
            parts = [p.strip() for p in rule.split(",", 2)]
        if len(parts) < 2:
            continue

        rule_type = parts[0].upper()
        # parts[1] is the bare value; per-rule options live in parts[2:]
        value = parts[1] if rule_type == "URL-REGEX" else parts[1].lower()

        if rule_type == "URL-REGEX" and url is not None:
            if re.search(value, url):
                return True
        elif rule_type == "AND" and (domain_boundary := DOMAIN_SUFFIX_EXCEPTION_RE.fullmatch(rule)):
            suffix, excluded_type, excluded_host = domain_boundary.groups()
            excluded = domain_lower == excluded_host or (
                excluded_type.lower() == "domain-suffix" and domain_lower.endswith("." + excluded_host)
            )
            if not excluded and (domain_lower == suffix or domain_lower.endswith("." + suffix)):
                return True
        elif rule_type == "AND" and (domain_port := DOMAIN_PORT_RULE_RE.fullmatch(rule)):
            host, rule_port = domain_port.groups()
            if domain_lower == host.lower() and port == int(rule_port):
                return True
        elif (rule_type == "AND" and address is not None and protocol == "UDP"
              and (media_rule := UDP_MEDIA_RULE_RE.fullmatch(rule))):
            ports, _, prefix = media_rule.groups()
            first, _, last = ports.partition("-")
            if int(first) <= port <= int(last or first) and address in ipaddress.ip_network(prefix):
                return True
        elif rule_type in ("IP-CIDR", "IP-CIDR6") and address is not None:
            if address in ipaddress.ip_network(value, strict=False):
                return True
        elif rule_type == "DOMAIN":
            if domain_lower == value:
                return True
        elif rule_type == "DOMAIN-SUFFIX":
            if domain_lower == value:
                return True
            if domain_lower.endswith("." + value):
                return True
        elif rule_type == "DOMAIN-KEYWORD":
            if value in domain_lower:
                return True
        elif rule_type == "DOMAIN-WILDCARD":
            # Surge wildcards: * → any run of characters, ? → single character
            pattern = "^" + re.escape(value).replace(r"\*", ".*").replace(r"\?", ".") + "$"
            if re.match(pattern, domain_lower):
                return True

    return False


def load_routing_order() -> list[tuple[str, str]]:
    """Parse routing order from Linnux.conf, or return fallback."""
    if not CONF_FILE.exists():
        return FALLBACK_ORDER

    order: list[tuple[str, str]] = []
    content = CONF_FILE.read_text(encoding="utf-8", errors="replace")

    in_rule_section = False
    for line in content.splitlines():
        line = line.strip()

        if line == "[Rule]":
            in_rule_section = True
            continue
        if in_rule_section and line.startswith("[") and line.endswith("]"):
            break
        if not in_rule_section:
            continue

        # AND,((PROTOCOL,UDP),(DEST-PORT,3478),(RULE-SET,url)),POLICY
        m_udp_rs = re.match(
            r"AND,\(\(PROTOCOL,(UDP|TCP)\),\(DEST-PORT,([0-9]{1,5})\),\(RULE-SET,.*?/Rule/([A-Za-z0-9_]+\.list)\)\),([^,]+)(?:,|$)",
            line,
        )
        if m_udp_rs:
            order.append((m_udp_rs.group(3), m_udp_rs.group(4), m_udp_rs.group(1), int(m_udp_rs.group(2))))
            continue

        # RULE-SET,url,POLICY
        m = re.match(
            r"RULE-SET,.*?/Rule/([A-Za-z0-9_]+\.list),([^,]+)(?:,|$)", line
        )
        if m:
            ruleset_name = m.group(1)
            policy = m.group(2)
            order.append((ruleset_name, policy))
            continue

        # RULE-SET,LAN,DIRECT
        m_lan = re.match(r"RULE-SET,LAN,([^,]+)(?:,|$)", line)
        if m_lan:
            order.append(("LAN", m_lan.group(1)))
            continue

        # DOMAIN,xxx,POLICY — inline rule in conf (e.g. cn.bing.com,DIRECT)
        m_domain = re.match(r"(DOMAIN|DOMAIN-SUFFIX),([^,]+),([^,]+)(?:,|$)", line)
        if m_domain:
            order.append(("CONF-INLINE", m_domain.group(3), m_domain.group(1), m_domain.group(2)))
            continue

        # RULE-SET,WeChat,WeChat (inline ruleset mirrors Rule/WeChat.list)
        m_inline_wechat = re.match(r"RULE-SET,WeChat,([^,]+)(?:,|$)", line)
        if m_inline_wechat:
            order.append(("WeChat.list", m_inline_wechat.group(1)))
            continue

        # FINAL,policy
        m_final = re.match(r"FINAL,([^,]+)(?:,|$)", line)
        if m_final:
            order.append(("FINAL", m_final.group(1)))
            continue

    return order if order else FALLBACK_ORDER


def simulate_routing(domain: str, routing_order: list[tuple[str, str]],
                     rulesets: dict[str, set[str]], *, port: int = 443,
                     protocol: str = "TCP") -> str:
    """Simulate first-match routing for a domain.

    Returns the matched ruleset name (or DIRECT/Global/policy name).
    """
    url = domain if domain.startswith(("http://", "https://")) else None
    if url:
        parsed = urlsplit(url)
        domain = parsed.hostname or ""
        port = parsed.port if parsed.port is not None else (80 if parsed.scheme == "http" else 443)
    domain = domain.lower().rstrip(".")
    for entry in routing_order:
        ruleset_name = entry[0]
        policy = entry[1]

        if ruleset_name == "CONF-INLINE":
            # entry = ("CONF-INLINE", policy, rule_type, value)
            rule_type = entry[2]
            value = entry[3]
            if rule_type == "DOMAIN" and domain == value.lower():
                return f"CONF-INLINE→{policy}"
            if rule_type == "DOMAIN-SUFFIX" and (domain == value.lower() or domain.endswith("." + value.lower())):
                return f"CONF-INLINE→{policy}"
            continue

        if ruleset_name == "LAN":
            # LAN matches RFC 1918 / loopback
            if re.match(r"^(10\.|172\.(1[6-9]|2\d|3[01])\.|192\.168\.|127\.)", domain):
                return f"LAN→{policy}"
            continue

        if ruleset_name == "FINAL":
            return f"FINAL→{policy}"

        # Check if this is a .list ruleset (optionally gated by protocol & port)
        if len(entry) == 4 and (protocol.upper() != entry[2] or port != entry[3]):
            continue
        if ruleset_name in rulesets:
            if match_domain(domain, rulesets[ruleset_name], url=url, port=port, protocol=protocol):
                return f"{ruleset_name}→{policy}"

    return "FINAL→Global"  # unreachable fallback


def matches_expected(actual: str, expected_ruleset: str, expected_policy: str) -> bool:
    """Assert both rule ownership and policy; missing policy fails closed."""
    matched, separator, policy = actual.partition("→")
    if not separator or not expected_policy or policy != expected_policy:
        return False
    if expected_ruleset == "DIRECT":
        return policy == "DIRECT"
    if expected_ruleset == "Global":
        return matched in ("Global.list", "FINAL")
    return matched == expected_ruleset


def main() -> int:
    # The report prints ✅/❌; force UTF-8 so it doesn't crash under a
    # non-UTF-8 default console encoding (e.g. GBK on Chinese Windows).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    # Load routing order
    routing_order = load_routing_order()
    print("Coverage: domains, literal CIDR addresses and supplied URLs; DNS, ASN, process and SNI/HTTP Host are not simulated.")
    print(f"Loaded routing order: {len(routing_order)} steps")

    # Load all .list files
    rulesets: dict[str, set[str]] = {}
    for list_file in sorted(RULE_DIR.glob("*.list")):
        name = list_file.name
        rulesets[name] = load_ruleset(list_file)
        rule_count = len(rulesets[name])
        print(f"  Loaded {name}: {rule_count} rules")

    if not rulesets:
        print("ERROR: No .list files found in Rule/")
        return 1

    # Load test cases
    if not TEST_CSV.exists():
        print(f"\nERROR: Test CSV not found: {TEST_CSV}")
        return 1

    test_cases: list[dict[str, str]] = []
    with open(TEST_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            test_cases.append(row)

    if not test_cases:
        print("No test cases found")
        return 1

    # Simulate routing
    print(f"\n{'='*70}")
    print(f"Running {len(test_cases)} routing tests...")
    print(f"{'='*70}\n")

    passed = 0
    failed: list[dict] = []

    for tc in test_cases:
        domain = tc["domain"].strip()
        expected = tc["expected_ruleset"].strip()
        note = tc.get("note", "").strip()

        actual = simulate_routing(domain, routing_order, rulesets)

        expected_policy = tc.get("expected_policy", "").strip()
        success = matches_expected(actual, expected, expected_policy)
        expected = f"{expected}→{expected_policy}"

        status = "✅" if success else "❌"
        if success:
            passed += 1
        else:
            failed.append({"domain": domain, "expected": expected, "actual": actual, "note": note})

        print(f"  {status} {domain:40s} → {actual:35s} (expected: {expected})"
              + (f"  # {note}" if note else ""))

    # Summary
    total = len(test_cases)
    print(f"\n{'='*70}")
    print(f"Results: {passed}/{total} passed"
          + (f", {len(failed)} FAILED" if failed else ", all passed! ✅"))
    print(f"{'='*70}")

    if failed:
        print(f"\n❌ FAILURES ({len(failed)}):")
        for f_entry in failed:
            print(f"  • {f_entry['domain']} — expected: {f_entry['expected']}, got: {f_entry['actual']}"
                  + (f"  ({f_entry['note']})" if f_entry['note'] else ""))

    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
