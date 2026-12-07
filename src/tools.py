from __future__ import annotations

from typing import Any, Dict

"""Deterministic business tools. All rates are labelled as demo constants."""

# CNY per 1 unit of local currency. Demo constants, NOT live market rates.
DEMO_RATES = {"US": 7.25, "EU": 7.85, "JP": 0.048}
DEMO_SHIPPING_CNY = 18.0
DEMO_COMMISSION = 0.15
DEMO_TARGET_MARGIN = 0.35
DEMO_HS_CODES = {"drinkware": "9617.00", "electronics": "8517.62", "apparel": "6109.10"}


def suggest_price(product: Any, competitors: list[Dict[str, Any]]) -> Dict[str, Any]:
    market = product.target_market
    rate = DEMO_RATES.get(market, DEMO_RATES["US"])
    base_cny = product.cost_cny + DEMO_SHIPPING_CNY
    floor_local = base_cny / (1 - DEMO_COMMISSION - DEMO_TARGET_MARGIN) / rate
    competitor_avg = (
        sum(c["price_usd"] for c in competitors) / len(competitors) if competitors else floor_local
    )
    suggested = round(min(floor_local * 1.15, competitor_avg * 0.85), 2)
    return {
        "currency": {"US": "USD", "EU": "EUR", "JP": "JPY"}.get(market, "USD"),
        "cny_per_unit": rate,
        "cost_cny": product.cost_cny,
        "shipping_cny": DEMO_SHIPPING_CNY,
        "commission_rate": DEMO_COMMISSION,
        "target_margin": DEMO_TARGET_MARGIN,
        "floor_price": round(floor_local, 2),
        "competitor_avg": round(competitor_avg, 2),
        "suggested_price": suggested,
        "rationale": "取 成本底线×1.15 与 竞品均价×0.85 的较小值，避免定价高于竞品带",
        "hs_code": DEMO_HS_CODES.get(product.category, "需人工归类"),
        "disclaimer": "汇率为演示固定值，非实时行情；HS 编码需以海关裁定为准",
    }
