"""Explicit upstream exclusion contract; Manual includes remain authoritative."""
from __future__ import annotations

from pathlib import Path
import re
from rule_validator import ALLOWED_TYPES, DOMAIN_VALUE_RE, DOMAIN_WILDCARD_VALUE_RE

DOMAIN_TYPES = {'DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-KEYWORD', 'DOMAIN-WILDCARD'}


def exclusion_key(rule: str) -> str:
    parts = [part.strip() for part in rule.strip().split(',')]
    # Only domain identity is case-insensitive. Do not discard IP options or
    # lowercase regex/process values whose semantics can be case-sensitive.
    if parts[0].upper() in DOMAIN_TYPES and len(parts) >= 2:
        return ','.join([parts[0].lower(), parts[1].lower()])
    return rule.strip()


def read_exclusions(path: Path) -> list[str]:
    rules = []
    for number, raw in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        rule = raw.strip()
        if not rule or rule.startswith('#'):
            continue
        parts = [part.strip() for part in rule.split(',')]
        rule_type = parts[0].upper()
        if len(parts) < 2 or rule_type not in ALLOWED_TYPES or not parts[1]:
            raise ValueError(f'{path.name}:{number}: exclusion requires an explicit rule type and value')
        if rule_type in DOMAIN_TYPES:
            pattern = (re.compile(r'[a-z0-9._-]+') if rule_type == 'DOMAIN-KEYWORD' else
                       DOMAIN_WILDCARD_VALUE_RE if rule_type == 'DOMAIN-WILDCARD' else DOMAIN_VALUE_RE)
            if not pattern.fullmatch(parts[1].lower()) or any(p.lower() != 'extended-matching' for p in parts[2:]):
                raise ValueError(f'{path.name}:{number}: invalid domain exclusion')
        rules.append(rule)
    return rules
