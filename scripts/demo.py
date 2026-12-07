from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.llm_gateway import ResilientGateway  # noqa: E402
from src.models import Product  # noqa: E402
from src.rag import KnowledgeBase  # noqa: E402
from src.state_graph import StateGraph  # noqa: E402
from src.trace import TraceWriter  # noqa: E402


def build():
    kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
    seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
    gateway = ResilientGateway(mode=os.environ.get("LLM_MODE", "mock"))
    graph = StateGraph(kb, gateway, seed["competitors"])
    return graph, Product.from_dict(seed["product"]), seed


def main(approve: bool = False, run_id: str = "demo-run-001") -> int:
    graph, product, seed = build()
    result = graph.run(product, run_id=run_id, approve=approve)

    print("=" * 68)
    print(f"  crossborder-ai-copilot  |  run_id={result.run_id}  mode={os.environ.get('LLM_MODE', 'mock')}")
    print("=" * 68)
    print(f"  SKU      : {product.sku}   {product.title}")
    print(f"  Market   : {product.target_market}")
    print(f"  Approved : {result.approved}    Blocked: {result.blocked}    Degraded: {result.degraded}")
    print("-" * 68)
    for step, sr in result.steps.items():
        extra = ""
        if step == "compliance":
            extra = f"  violations={len(sr.payload.get('violations', []))}  cites={len(sr.evidence)}"
        if step == "pricing":
            extra = f"  suggested={sr.payload['suggested_price']} {sr.payload['currency']}"
        print(f"  {step:<12} {sr.status:<18}{extra}")
    print("-" * 68)
    print(f"  Trace    : {len(result.trace)} events ({', '.join(result.steps)} + graph)")
    print(f"  Cost     : Y{result.total_cost_cny:.6f}   (mock 模式为 0；真实模式按单价计)")
    print(f"  Latency  : {result.total_latency_ms:.2f} ms")
    print(f"  Side fx  : {len(graph.write_log)} knowledge entries written")
    print(f"  Quote    : 检索无依据时拒答，不编造；违规判定由代码执行")
    print("=" * 68)

    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    graph.to_json(result, reports / "demo_run.json")

    TraceWriter.from_events(result.run_id, result.trace).to_json(reports / "demo_trace.json")

    # 静态演示页（web/offline_data.js / web/preview.html / docs/index.html）统一由
    # scripts/record_offline_demo.py 生成；两个脚本不再写同一批文件，避免互相覆盖。
    print("  Wrote: reports/demo_run.json, reports/demo_trace.json")
    print("  Static demo pages -> python scripts/record_offline_demo.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(approve="--approve" in sys.argv))
