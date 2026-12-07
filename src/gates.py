from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

"""Deterministic gates.

Design rule: compliance and schema decisions are made by code, never by an LLM.
Every rule carries a policy_id that MUST exist in knowledge/policies.json so the
frontend can show the exact source text behind a rejection.
"""

BANNED_RULES: List[Tuple[str, str, str, str]] = [
    # (term, rule_id, policy_id, scope) ; scope = "all" or a market code
    ("best", "ADS-001", "P-ADS-001", "all"),
    ("100% safe", "ADS-002", "P-ADS-002", "all"),
    ("guaranteed", "ADS-003", "P-ADS-003", "all"),
    ("cure", "ADS-004", "P-ADS-004", "all"),
    ("fda approved", "ADS-005", "P-ADS-005", "all"),
    ("最", "ADS-006", "P-ADS-006", "all"),
    ("第一", "ADS-007", "P-ADS-007", "all"),
    ("绝对", "ADS-008", "P-ADS-008", "all"),
    ("hypoallergenic", "US-001", "P-US-001", "US"),
    ("fda certified", "US-002", "P-US-002", "US"),
    ("ce certified", "EU-001", "P-EU-001", "EU"),
    ("医薬品", "JP-001", "P-JP-001", "JP"),
    ("最安値", "JP-002", "P-JP-002", "JP"),
]

NUMBER_CLAIM = re.compile(r"(\d+(?:\.\d+)?)\s*(ml|oz|w|gb|mah|hours|小时|天)\b", re.I)

REQUIRED_LISTING_FIELDS = ("title", "bullets", "keywords")


def check_banned_terms(text: str, market: str = "all") -> List[Dict[str, Any]]:
    """Return violations. Pure string matching, no model involved."""
    lowered = text.lower()
    found: List[Dict[str, Any]] = []
    for term, rule_id, policy_id, scope in BANNED_RULES:
        if scope != "all" and scope != market:
            continue
        if term.lower() in lowered:
            idx = lowered.find(term.lower())
            found.append(
                {
                    "term": term,
                    "rule_id": rule_id,
                    "policy_id": policy_id,
                    "snippet": text[max(0, idx - 24) : idx + len(term) + 24],
                }
            )
    return found


def check_grounded_numbers(product: Any, text: str) -> List[Dict[str, Any]]:
    """Flag numeric specs that do not appear anywhere in the source product data."""
    source = " ".join([product.title] + list(product.bullets)).lower()
    issues: List[Dict[str, Any]] = []
    for match in NUMBER_CLAIM.finditer(text):
        claim = match.group(0).lower().replace(" ", "")
        normalized_source = source.replace(" ", "")
        if claim not in normalized_source:
            issues.append({"claim": match.group(0), "reason": "未在商品原始资料中出现"})
    return issues


def validate_listing_schema(payload: Dict[str, Any]) -> List[str]:
    """Structural validation of the LLM output. Fails loudly, never silently."""
    errors: List[str] = []
    for field_name in REQUIRED_LISTING_FIELDS:
        if field_name not in payload:
            errors.append(f"missing field: {field_name}")
    title = payload.get("title", "")
    if isinstance(title, str) and (len(title) < 8 or len(title) > 200):
        errors.append("title length out of range [8, 200]")
    bullets = payload.get("bullets", [])
    if not isinstance(bullets, list) or not (1 <= len(bullets) <= 8):
        errors.append("bullets must be a list of 1..8 items")
    keywords = payload.get("keywords", [])
    if not isinstance(keywords, list) or len(keywords) == 0:
        errors.append("keywords must be a non-empty list")
    return errors
