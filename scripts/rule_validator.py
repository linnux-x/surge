"""Shared Surge rule validation logic.

Used by both generate_rules.py (inline validation during generation)
and validate_surge_repo.py (post-generation repository checks).

Single function: validate_rule_file(path, lines) → list of error strings.
"""

from __future__ import annotations

import ipaddress
import re
import sys
from collections import Counter
from pathlib import Path

# Ensure scripts/ is on the path so 'import policy' works when this module
# is imported from outside the scripts directory.
_scripts_dir = str(Path(__file__).resolve().parent)
if _scripts_dir not in sys.path:
    sys.path.insert(0, _scripts_dir)

from cidr_rules import redundant_cidr_indices
from policy import (
    CHINA_FALLBACK_EXCLUDE_PATTERNS,
    FASTCOM_RE,
    FASTCOM_RULESETS,
    GITHUB_RE,
    SHARED_CDN_PARENTS,
    SHARED_INFRA_EXEMPT_FILES as SHARED_THIRD_PARTY_EXEMPT,
    SHARED_THIRD_PARTY_DOMAINS,
    SHARED_THIRD_PARTY_SUFFIXES,
    RISKY_DOMAIN_KEYWORDS,  # re-exported for existing importers
    is_risky_domain_keyword,
    violates_routing_boundary,
)

ALLOWED_TYPES = {
    "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD",
    "IP-CIDR", "IP-CIDR6", "IP-ASN",
    "GEOIP", "USER-AGENT", "PROCESS-NAME", "URL-REGEX",
    "AND", "OR", "NOT",
}
OPTION_TOKENS = {"no-resolve", "extended-matching"}
SUKKAW_MARKER = re.compile(
    r"(?:7h1[5s][._-]ru[1l]3[5s]3t[._-]1[5s][._-]m[4a]d3[._-]by[._-]5ukk4w|"
    r"skk\.moe/ruleset-watermark)",
    re.I,
)
DOMAIN_VALUE_RE = re.compile(r"^[a-z0-9](?:[a-z0-9._-]*[a-z0-9])?$")
DOMAIN_WILDCARD_VALUE_RE = re.compile(r"^[a-z0-9*?](?:[a-z0-9.*?-]*[a-z0-9*?])?$")
DOMAIN_PORT_RULE_RE = re.compile(r"AND,\(\(DOMAIN,([^,()]+)\),\(DEST-PORT,([0-9]{1,5})\)\)", re.I)
UDP_MEDIA_RULE_RE = re.compile(
    r"AND,\(\(PROTOCOL,UDP\),\(DEST-PORT,(3478(?:-3481)?)\),\((IP-CIDR6?),([0-9a-f.:]+/[0-9]+),no-resolve\)\)",
    re.I,
)
UDP_MEDIA_PORTS = {"AI.list": "3478", "Microsoft.list": "3478-3481"}
DOMAIN_SUFFIX_EXCEPTION_RE = re.compile(
    r"AND,\(\(DOMAIN-SUFFIX,([^,()]+)\),\(NOT,\(\((DOMAIN(?:-SUFFIX)?),([^,()]+)\)\)\)\)",
    re.I,
)
TELEGRAM_DNS_EXCEPTION = (
    "AND,((PROCESS-NAME,telegram-desktop),"
    "(NOT,((OR,((DOMAIN,dns.google),(DOMAIN,dns.google.com),"
    "(IP-CIDR,8.8.8.8/32,no-resolve),(IP-CIDR,8.8.4.4/32,no-resolve),"
    "(IP-CIDR6,2001:4860:4860::8888/128,no-resolve),"
    "(IP-CIDR6,2001:4860:4860::8844/128,no-resolve))))))"
)
CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")

PAYPAL_CN_DOMAINS = {
    "anfutong.cn", "anfutong.com", "anfutong.com.cn",
    "beibao.cn", "beibao.com", "beibao.com.cn",
    "paypal.cn", "paypal.com.cn", "paypal.net.cn", "paypal.org.cn",
    "paypal-corp.cn", "paypal-corp.com.cn",
    "paypal-notice.cn", "paypal-notice.com.cn",
    "paypalcommunity.cn", "paypalhere.cn", "paypalhere.com.cn",
    "paypalobjects.cn", "paypalobjects.com.cn",
    "xoom.net.cn", "xn--bnq297cix3a.cn",
}

def _is_opaque_subdomain_label(label: str) -> bool:
    """True for numeric, hex-ID, or short mixed-alphanumeric host labels."""
    if not label:
        return False
    if label.isdigit():
        return True
    if all(c in "0123456789abcdef" for c in label) and (any(c.isdigit() for c in label) or len(label) >= 8):
        return True
    return len(label) <= 6 and any(c.isdigit() for c in label) and not label.isalpha()


def validate_rule_file(lines: list[str], target_name: str) -> list[str]:
    """Validate a rule file's content against Surge syntax and project policies.

    Args:
        lines: Non-comment, non-empty lines from the rule file.
        target_name: Filename (e.g. 'AI.list', 'China.list').

    Returns:
        List of error strings (empty = valid).
    """
    errors: list[str] = []

    # Header check
    if any("Current Project Baseline" in line for line in lines[:5]):
        errors.append(f"{target_name}: obsolete Current Project Baseline section")

    counts = Counter(r.lower() for r in lines)
    duplicates = [r for r, cnt in counts.items() if cnt > 1]
    if duplicates:
        errors.append(f"{target_name}: {len(duplicates)} duplicate rules, examples: {duplicates[:5]}")

    networks: list[tuple[int, ipaddress.IPv4Network | ipaddress.IPv6Network, tuple[str, ...]]] = []

    for index, rule in enumerate(lines, start=1):
        if rule.upper().startswith("URL-REGEX,"):
            parts = ["URL-REGEX", rule.split(",", 1)[1].strip()]
        else:
            parts = [p.strip() for p in rule.split(",")]
        rule_type = parts[0].upper()
        low = rule.lower()

        if CONTROL_CHAR_RE.search(rule):
            errors.append(f"{target_name}:{index} control character in rule: {rule!r}")
        if "，" in rule:
            errors.append(f"{target_name}:{index} full-width comma in rule: {rule}")
        if any(part == "" for part in parts):
            errors.append(f"{target_name}:{index} empty field: {rule}")

        if rule_type not in ALLOWED_TYPES:
            errors.append(f"{target_name}:{index} unsupported rule type: {rule}")
            continue

        if rule_type == "AND" and (media_rule := UDP_MEDIA_RULE_RE.fullmatch(rule)):
            ports, cidr_type, prefix = media_rule.groups()
            try:
                network = ipaddress.ip_network(prefix)
            except ValueError as exc:
                errors.append(f"{target_name}:{index} invalid media CIDR: {exc}")
            else:
                version = 6 if cidr_type.upper() == "IP-CIDR6" else 4
                if UDP_MEDIA_PORTS.get(target_name) != ports or network.version != version or not network.is_global:
                    errors.append(f"{target_name}:{index} invalid UDP media rule: {rule}")
            continue

        if target_name == "Telegram.list" and low == TELEGRAM_DNS_EXCEPTION.lower():
            continue

        if rule_type == "AND" and (domain_boundary := DOMAIN_SUFFIX_EXCEPTION_RE.fullmatch(rule)):
            suffix, _, excluded_host = domain_boundary.groups()
            if not DOMAIN_VALUE_RE.fullmatch(excluded_host) or not excluded_host.endswith("." + suffix):
                errors.append(f"{target_name}:{index} invalid domain suffix exception: {rule}")
            parts = ["DOMAIN-SUFFIX", suffix]
            rule_type = "DOMAIN-SUFFIX"

        if rule_type == "AND" and (domain_port := DOMAIN_PORT_RULE_RE.fullmatch(rule)):
            host, port = domain_port.groups()
            if not 1 <= int(port) <= 65535:
                errors.append(f"{target_name}:{index} invalid destination port: {rule}")
            # Apply the existing domain syntax and ownership checks to the sub-rule.
            parts = ["DOMAIN", host]
            rule_type = "DOMAIN"

        if rule_type not in {"AND", "OR", "NOT"} and len(parts) < 2:
            errors.append(f"{target_name}:{index} missing value: {rule}")
            continue

        for option in parts[2:]:
            if option.lower() not in OPTION_TOKENS:
                errors.append(f"{target_name}:{index} invalid option or policy name: {rule}")

        if rule_type == "GEOIP" and (len(parts) < 2 or not re.fullmatch(r"[A-Z]{2}", parts[1])):
            errors.append(f"{target_name}:{index} non-standard GEOIP code: {rule}")

        if SUKKAW_MARKER.search(low):
            errors.append(f"{target_name}:{index} SukkaW marker leaked: {rule}")

        # Domain checks
        if rule_type in {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD"} and len(parts) >= 2:
            value = parts[1]
            if value != value.lower():
                errors.append(f"{target_name}:{index} domain not lowercase: {rule}")
            if "://" in value or "/" in value:
                errors.append(f"{target_name}:{index} domain contains URL scheme/path: {rule}")
            if " " in value or "\t" in value:
                errors.append(f"{target_name}:{index} domain contains whitespace: {rule}")
            if rule_type in {"DOMAIN", "DOMAIN-SUFFIX"} and not DOMAIN_VALUE_RE.fullmatch(value):
                errors.append(f"{target_name}:{index} invalid domain value: {rule}")
            if rule_type == "DOMAIN-WILDCARD":
                if not any(ch in value for ch in "*?"):
                    errors.append(f"{target_name}:{index} DOMAIN-WILDCARD without wildcard: {rule}")
                if not DOMAIN_WILDCARD_VALUE_RE.fullmatch(value):
                    errors.append(f"{target_name}:{index} invalid DOMAIN-WILDCARD value: {rule}")

        if rule_type == "IP-ASN" and len(parts) >= 2 and not re.fullmatch(r"\d+", parts[1]):
            errors.append(f"{target_name}:{index} invalid IP-ASN: {rule}")

        # Policy name check
        if rule_type in {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD",
                         "IP-CIDR", "IP-CIDR6", "IP-ASN",
                         "USER-AGENT", "PROCESS-NAME"}:
            if len(parts) >= 3 and parts[2].lower() not in OPTION_TOKENS:
                errors.append(f"{target_name}:{index} possible policy name: {rule}")

        # Numeric DOMAIN-KEYWORD
        if rule_type == "DOMAIN-KEYWORD" and len(parts) >= 2 and \
                re.match(r"^[0-9]+([.][0-9]+){1,3}[.]?$", parts[1]):
            errors.append(f"{target_name}:{index} numeric DOMAIN-KEYWORD: {rule}")

        # ── Project-specific policies ──

        if violates_routing_boundary(target_name, ",".join(parts)):
            errors.append(f"{target_name}:{index} rule outside the service boundary: {rule}")
        options_lower = {p.lower() for p in parts[2:]}
        if target_name == "China.list" and rule_type in {"IP-CIDR", "IP-CIDR6", "IP-ASN"}:
            errors.append(f"{target_name}:{index} IP rule in China.list: {rule}")
        if target_name == "China_IP.list" and rule_type in {"IP-CIDR", "IP-CIDR6", "IP-ASN"} and \
                "no-resolve" in options_lower:
            errors.append(f"{target_name}:{index} no-resolve in China_IP.list: {rule}")
        if target_name != "China_IP.list" and rule_type in {"IP-CIDR", "IP-CIDR6", "IP-ASN"} and \
                "no-resolve" not in options_lower:
            errors.append(f"{target_name}:{index} missing no-resolve: {rule}")

        if target_name == "Microsoft.list" and GITHUB_RE.search(low):
            errors.append(f"{target_name}:{index} GitHub in Microsoft.list: {rule}")
        if target_name not in FASTCOM_RULESETS and FASTCOM_RE.search(low):
            errors.append(f"{target_name}:{index} fast.com outside Netflix and GlobalMedia: {rule}")
        if target_name != "CDN.list" and rule_type == "DOMAIN-SUFFIX" and \
                len(parts) >= 2 and parts[1].lower() in SHARED_CDN_PARENTS:
            errors.append(f"{target_name}:{index} shared CDN outside CDN.list: {rule}")
        if target_name == "China.list" and \
                any(p.search(low) for p in CHINA_FALLBACK_EXCLUDE_PATTERNS):
            errors.append(f"{target_name}:{index} non-China media in China.list: {rule}")

        # ── Shared third-party infrastructure ──
        if (target_name not in SHARED_THIRD_PARTY_EXEMPT and
                rule_type in {"DOMAIN", "DOMAIN-SUFFIX"} and len(parts) >= 2):
            domain_val = parts[1].lower()

            if domain_val in SHARED_THIRD_PARTY_DOMAINS:
                errors.append(f"{target_name}:{index} shared third-party domain: {rule}")
            if rule_type == "DOMAIN-SUFFIX" and domain_val in SHARED_THIRD_PARTY_SUFFIXES:
                errors.append(f"{target_name}:{index} shared third-party suffix: {rule}")
            elif rule_type == "DOMAIN-SUFFIX":
                for suffix in SHARED_THIRD_PARTY_SUFFIXES:
                    if domain_val.endswith(f".{suffix}"):
                        sub = domain_val[:-(len(suffix) + 1)]
                        first_label = sub.split(".")[0].lower()
                        if _is_opaque_subdomain_label(first_label):
                            errors.append(f"{target_name}:{index} opaque shared subdomain: {rule}")
                        break

        # ── PayPal CN domains ──
        if target_name == "PayPal.list" and rule_type in {"DOMAIN", "DOMAIN-SUFFIX"} and \
                len(parts) >= 2:
            domain_val = parts[1].lower()
            if domain_val in PAYPAL_CN_DOMAINS:
                errors.append(f"{target_name}:{index} PayPal CN domain: {rule}")
            elif rule_type == "DOMAIN-SUFFIX":
                for cn_dom in PAYPAL_CN_DOMAINS:
                    if domain_val == cn_dom or domain_val.endswith(f".{cn_dom}"):
                        errors.append(f"{target_name}:{index} PayPal CN domain: {rule}")
                        break

        # ── Opaque CDN edge nodes ──
        if (target_name != "CDN.list" and target_name not in SHARED_THIRD_PARTY_EXEMPT and
                rule_type in {"DOMAIN", "DOMAIN-SUFFIX"} and len(parts) >= 2):
            domain_val = parts[1].lower()
            for parent in SHARED_CDN_PARENTS:
                if domain_val.endswith(f".{parent}") or (rule_type == "DOMAIN" and domain_val == parent):
                    sub = domain_val[:-len(parent) - 1] if domain_val.endswith(f".{parent}") else ""
                    # 多级 CNAME 链（如 cl2.apple.com.edgekey.net.globalredir.akadns.net）带明确服务域上下文，仅检查单级边节点标签
                    if sub and "." not in sub and _is_opaque_subdomain_label(sub):
                        errors.append(f"{target_name}:{index} opaque CDN node: {rule}")
                    break

        # ── CIDR checks ──
        if rule_type in {"IP-CIDR", "IP-CIDR6"} and len(parts) >= 2:
            try:
                network = ipaddress.ip_network(parts[1], strict=False)
            except ValueError as exc:
                errors.append(f"{target_name}:{index} invalid CIDR {parts[1]!r}: {exc}")
            else:
                options = tuple(sorted(p.lower() for p in parts[2:]))
                networks.append((index, network, options))

    # Keep diagnostic order and line numbers independent of coverage indexing.
    redundant = redundant_cidr_indices(networks)
    for index, network, _ in networks:
        if index in redundant:
            errors.append(f"{target_name}:{index} redundant CIDR: {network}")

    return errors


def warn_rule_file(lines: list[str], target_name: str) -> list[str]:
    """Return non-fatal warnings for risky but Surge-valid rules."""
    warnings: list[str] = []
    for index, rule in enumerate(lines, start=1):
        parts = [p.strip() for p in rule.split(",")]
        if len(parts) < 2:
            continue
        if parts[0].upper() == "DOMAIN-KEYWORD":
            if is_risky_domain_keyword(parts[1]):
                warnings.append(
                    f"{target_name}:{index} risky DOMAIN-KEYWORD requires review: {rule}"
                )
    return warnings


def parse_total_header(path: Path) -> int | None:
    """Extract # TOTAL: from a rule file's header."""
    try:
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines()[:20]:
            m = re.match(r"#\s*TOTAL:\s*(\d+)\s*$", raw)
            if m:
                return int(m.group(1))
    except (OSError, UnicodeDecodeError):
        pass
    return None


def non_comment_rules(path_or_lines: Path | list[str]) -> list[str]:
    """Extract non-comment, non-empty lines from a file path or list of lines."""
    if isinstance(path_or_lines, Path):
        lines = path_or_lines.read_text(encoding="utf-8", errors="replace").splitlines()
    else:
        lines = path_or_lines
    return [s.strip() for s in lines if s.strip() and not s.strip().startswith("#")]
