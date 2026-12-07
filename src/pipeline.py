from __future__ import annotations

import json
import time
from collections import Counter
from typing import Any, Dict, List

from . import gates, tools
from .models import Product, StepResult
from .trace import TraceWriter

STEPS = ("insight", "listing", "compliance", "pricing", "support")

_STOPWORDS = {
    "the", "a", "an", "and", "or", "is", "are", "for", "in", "my", "it", "to", "of",
    "with", "but", "so", "far", "not", "no", "this", "that", "i", "was", "does", "came",
}


def _candidate_points(product: Product) -> List[str]:
    counter: Counter = Counter()
    for review in product.reviews:
        for word in review.lower().replace(",", " ").replace(".", " ").split():
            clean = word.strip("()")
            if len(clean) > 3 and clean not in _STOPWORDS and not clean.isdigit():
                counter[clean] += 1
    words = [w for w, _ in counter.most_common(5)]
    return words + [b for b in product.bullets[:2]]


def _emit_llm(trace: TraceWriter, step: str, task: str, gateway: Any, payload: Dict[str, Any]) -> Any:
    started = time.perf_counter()
    result = gateway.generate(task, payload)
    latency = (time.perf_counter() - started) * 1000
    trace.emit(
        step,
        "llm_call",
        {"task": task, "provider": result.provider, "error": result.error},
        latency_ms=latency,
        tokens_in=result.tokens_in,
        tokens_out=result.tokens_out,
        cost_cny=result.cost_cny,
    )
    if result.degraded:
        trace.emit(
            step,
            "llm_degraded",
            {"reason": result.error, "fallback": "deterministic template"},
        )
    return result


def step_insight(ctx: Dict[str, Any]) -> StepResult:
    product: Product = ctx["product"]
    trace: TraceWriter = ctx["trace"]
    candidates = _candidate_points(product)
    trace.emit("insight", "node_start", {"review_count": len(product.reviews)})
    result = _emit_llm(ctx["trace"], "insight", "insight", ctx["gateway"], {"product": ctx["product_raw"], "candidates": candidates})
    payload = json.loads(result.text)
    payload["review_count"] = len(product.reviews)
    payload["candidates"] = candidates
    trace.emit("insight", "node_end", {"selling_points": len(payload.get("selling_points", []))})
    return StepResult("insight", "ok", payload, degraded=result.degraded)


def step_listing(ctx: Dict[str, Any]) -> StepResult:
    result = _emit_llm(ctx["trace"], "listing", "listing", ctx["gateway"], {"product": ctx["product_raw"]})
    payload = json.loads(result.text)
    errors = gates.validate_listing_schema(payload)
    ctx["trace"].emit("listing", "schema_validation", {"errors": errors})
    if errors:
        return StepResult("listing", "blocked", {"errors": errors, "raw": payload}, note="结构校验未通过，流程终止")
    ctx["trace"].emit("listing", "node_end", {"lang": payload.get("lang"), "bullets": len(payload["bullets"])})
    return StepResult("listing", "ok", payload, degraded=result.degraded)


def step_compliance(ctx: Dict[str, Any]) -> StepResult:
    product: Product = ctx["product"]
    listing = ctx["steps"]["listing"].payload
    kb = ctx["kb"]
    query = f"{product.category} {product.target_market} 标题 描述 禁用词 合规 政策"
    answer = kb.answer(query, top_k=5, mode="hybrid")
    ctx["trace"].emit(
        "compliance",
        "rag_retrieval",
        {"query": query, "hits": [e.doc_id for e in answer["evidence"]], "abstained": answer["abstained"], "similarity": answer["best_similarity"]},
    )
    text = " ".join([listing.get("title", "")] + list(listing.get("bullets", [])))
    banned = gates.check_banned_terms(text, product.target_market)
    numbers = gates.check_grounded_numbers(product, text)
    ctx["trace"].emit(
        "compliance",
        "gate_evaluation",
        {"banned": len(banned), "ungrounded_numbers": len(numbers), "engine": "deterministic-code"},
    )
    evidence = answer["evidence"]
    payload = {
        "abstained": answer["abstained"],
        "rag_answer": answer["answer"],
        "violations": banned,
        "ungrounded_numbers": numbers,
        "policies_checked": [e.doc_id for e in evidence],
        "engine": "LLM 只产草稿；违规判定由代码执行",
    }
    if banned or numbers:
        return StepResult("compliance", "blocked", payload, evidence, note="确定性闸门拦截，下游节点不执行")
    note = "检索无依据但代码闸门仍完整执行" if answer["abstained"] else ""
    return StepResult("compliance", "ok", payload, evidence, note=note)


def step_pricing(ctx: Dict[str, Any]) -> StepResult:
    product: Product = ctx["product"]
    payload = tools.suggest_price(product, ctx["competitors"])
    ctx["trace"].emit("pricing", "node_end", {"suggested": payload["suggested_price"], "currency": payload["currency"]})
    return StepResult("pricing", "ok", payload)


def step_support(ctx: Dict[str, Any]) -> StepResult:
    result = _emit_llm(ctx["trace"], "support", "support", ctx["gateway"], {"product": ctx["product_raw"]})
    draft = json.loads(result.text)
    if not ctx["approve"]:
        ctx["trace"].emit("support", "approval_required", {"effect": "write knowledge entries", "decision": "pending"})
        return StepResult(
            "support",
            "pending_approval",
            {"draft": draft, "effect": "write knowledge entries", "decision": "pending"},
            degraded=result.degraded,
            note="写操作需人工批准，未产生副作用",
        )
    entries = ctx.setdefault("written_entries", [])
    for item in draft["faq"]:
        entries.append({"run_id": ctx["run_id"], **item})
    ctx["trace"].emit("support", "write_committed", {"count": len(draft["faq"])})
    return StepResult("support", "ok", {"faq": draft["faq"], "committed": len(entries)}, degraded=result.degraded)


NODE_FUNCS = {
    "insight": step_insight,
    "listing": step_listing,
    "compliance": step_compliance,
    "pricing": step_pricing,
    "support": step_support,
}
