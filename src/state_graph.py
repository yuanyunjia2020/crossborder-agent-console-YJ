from __future__ import annotations

import json
import uuid
from pathlib import Path
from typing import Any, Dict, List

from .models import Product, RunResult
from .pipeline import NODE_FUNCS, STEPS
from .trace import TraceWriter

"""Explicit state graph.

Finite, enumerable transitions instead of a free-running ReAct loop:
  insight -> listing -> compliance -> pricing -> support -> END
A blocked node terminates the graph. Side effects require an approval flag and
are guarded by an idempotency key, so replays never duplicate writes.
"""

TRANSITIONS = {
    "insight": "listing",
    "listing": "compliance",
    "compliance": "pricing",
    "pricing": "support",
    "support": None,
}


class StateGraph:
    def __init__(self, kb: Any, gateway: Any, competitors: List[Dict[str, Any]] | None = None) -> None:
        self.kb = kb
        self.gateway = gateway
        self.competitors = competitors or []
        self._runs: Dict[str, RunResult] = {}
        self._write_log: List[Dict[str, Any]] = []

    @staticmethod
    def _load_raw(product: Product) -> Dict[str, Any]:
        return {
            "sku": product.sku,
            "title": product.title,
            "category": product.category,
            "cost_cny": product.cost_cny,
            "target_market": product.target_market,
            "bullets": product.bullets,
            "reviews": product.reviews,
        }

    def run(self, product: Product, run_id: str | None = None, approve: bool = False) -> RunResult:
        rid = run_id or uuid.uuid4().hex[:12]
        if rid in self._runs:
            cached = self._runs[rid]
            return cached

        trace = TraceWriter(rid)
        ctx: Dict[str, Any] = {
            "run_id": rid,
            "product": product,
            "product_raw": self._load_raw(product),
            "kb": self.kb,
            "gateway": self.gateway,
            "competitors": self.competitors,
            "trace": trace,
            "approve": approve,
            "steps": {},
            "write_log": self._write_log,
        }
        result = RunResult(run_id=rid, sku=product.sku, market=product.target_market, approved=approve)
        trace.emit("graph", "run_start", {"sku": product.sku, "market": product.target_market, "approve": approve})

        current: str | None = STEPS[0]
        while current is not None:
            node_func = NODE_FUNCS[current]
            step_result = node_func(ctx)
            ctx["steps"][current] = step_result
            result.steps[current] = step_result
            trace.emit(
                current,
                "node_result",
                {"status": step_result.status, "degraded": step_result.degraded, "note": step_result.note},
            )
            if step_result.status == "blocked":
                result.blocked = True
                trace.emit("graph", "run_blocked", {"at": current})
                break
            current = TRANSITIONS[current]

        if result.steps.get("support") and result.steps["support"].status == "ok":
            entries = ctx.get("written_entries", [])
            for entry in entries:
                if entry["run_id"] == rid:
                    self._write_log.append(entry)

        result.trace = trace.events
        result.degraded = any(s.degraded for s in result.steps.values())
        result.total_cost_cny = trace.total_cost()
        result.total_latency_ms = trace.total_latency()
        trace.emit(
            "graph",
            "run_end",
            {"blocked": result.blocked, "degraded": result.degraded, "steps_executed": list(result.steps)},
        )
        result.trace = trace.events
        self._runs[rid] = result
        return result

    @property
    def write_log(self) -> List[Dict[str, Any]]:
        return list(self._write_log)

    @staticmethod
    def replay(events: List[Any]) -> Dict[str, List[Dict[str, Any]]]:
        """Read-only reconstruction from a trace. Never re-executes side effects."""
        grouped: Dict[str, List[Dict[str, Any]]] = {}
        for e in events:
            grouped.setdefault(e.step, []).append(
                {"seq": e.seq, "event": e.event, "detail": e.detail, "latency_ms": e.latency_ms}
            )
        return grouped

    def to_json(self, result: RunResult, path: str | Path) -> None:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
