from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any, Dict

"""LLM gateway with an explicit, testable degradation path."""


@dataclass
class GatewayResult:
    text: str
    tokens_in: int
    tokens_out: int
    cost_cny: float
    provider: str
    degraded: bool = False
    error: str = ""


def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 3)


class MockLLM:
    """Deterministic, offline generator. Produces structured output without keys."""

    name = "mock"

    @staticmethod
    def _market_title(title: str, market: str) -> Dict[str, str]:
        prefixes = {
            "US": ("Stainless Steel Vacuum Insulated Tumbler", "en-US"),
            "EU": ("Edelstahl Vakuum-Isolierbecher", "de-DE"),
            "JP": ("ステンレス真空断熱タンブラー", "ja-JP"),
        }
        head, lang = prefixes.get(market, prefixes["US"])
        return {"title": f"{head} | {title}", "lang": lang}

    def generate(self, task: str, payload: Dict[str, Any]) -> str:
        product = payload["product"]
        if task == "insight":
            data = {
                "selling_points": payload.get("candidates", [])[:5],
                "pain_points": ["颜色选择偏少", "希望有更多容量规格"],
                "audience": "通勤与户外饮用人群",
                "summary": "评论集中于保温时长、容量与防指纹涂层，卖点以客观参数为主。",
            }
            return json.dumps(data, ensure_ascii=False)
        if task == "listing":
            localized = self._market_title(product["title"], product["target_market"])
            data = {
                "title": localized["title"],
                "lang": localized["lang"],
                "bullets": list(product["bullets"])[:5],
                "keywords": ["vacuum insulated", "stainless steel", "commute", "leak resistant"],
                "disclaimer": "参数均来自商品原始资料，未做数值推断。",
            }
            return json.dumps(data, ensure_ascii=False)
        if task == "support":
            data = {
                "faq": [
                    {"q": "是否支持退换货", "a": "依据 P-CS-001，签收后 30 天内可申请。", "policy_id": "P-CS-001"},
                    {"q": "材质与容量", "a": "依据 P-CAT-001，需展示容量与材质属性。", "policy_id": "P-CAT-001"},
                ]
            }
            return json.dumps(data, ensure_ascii=False)
        raise ValueError(f"unknown task: {task}")


class OpenAICompatibleLLM:
    """Minimal OpenAI-compatible client built on the standard library."""

    name = "openai-compatible"

    def __init__(self) -> None:
        self.base_url = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")
        self.api_key = os.environ.get("LLM_API_KEY", "")
        self.model = os.environ.get("LLM_MODEL", "qwen-plus")
        self.price_in = float(os.environ.get("LLM_PRICE_IN", "0.000004"))
        self.price_out = float(os.environ.get("LLM_PRICE_OUT", "0.000012"))
        self.timeout = float(os.environ.get("LLM_TIMEOUT", "3"))

    def generate(self, task: str, payload: Dict[str, Any]) -> str:
        if not self.api_key:
            raise RuntimeError("LLM_API_KEY is not set")
        body = json.dumps(
            {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": "You output strict JSON only."},
                    {"role": "user", "content": json.dumps({"task": task, **payload}, ensure_ascii=False)},
                ],
                "temperature": 0.2,
            },
            ensure_ascii=False,
        ).encode("utf-8")
        req = urllib.request.Request(
            self.base_url + "/chat/completions",
            data=body,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
        return raw["choices"][0]["message"]["content"]


class ResilientGateway:
    """Real model first; on any failure fall back to the deterministic template.

    Degradation is always recorded explicitly. It is never hidden behind a
    generic 'service unavailable' message.
    """

    def __init__(self, mode: str | None = None) -> None:
        self.mode = mode or os.environ.get("LLM_MODE", "mock")
        self.mock = MockLLM()
        self.real = OpenAICompatibleLLM()

    def generate(self, task: str, payload: Dict[str, Any]) -> GatewayResult:
        prompt_hint = json.dumps({"task": task, **payload}, ensure_ascii=False)
        tin = estimate_tokens(prompt_hint)
        if self.mode == "mock":
            text = self.mock.generate(task, payload)
            return GatewayResult(text, tin, estimate_tokens(text), 0.0, "mock")

        started = time.perf_counter()
        try:
            text = self.real.generate(task, payload)
            tout = estimate_tokens(text)
            cost = tin * self.real.price_in + tout * self.real.price_out
            return GatewayResult(text, tin, tout, cost, self.real.name)
        except (urllib.error.URLError, TimeoutError, KeyError, RuntimeError, ValueError) as exc:
            text = self.mock.generate(task, payload)
            return GatewayResult(
                text,
                tin,
                estimate_tokens(text),
                0.0,
                "mock-fallback",
                degraded=True,
                error=f"{type(exc).__name__}: {exc}",
            )
