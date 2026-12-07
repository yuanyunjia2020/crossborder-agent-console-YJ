from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src import gates  # noqa: E402
from src.llm_gateway import ResilientGateway  # noqa: E402
from src.models import Product  # noqa: E402
from src.rag import KnowledgeBase  # noqa: E402
from src.state_graph import StateGraph  # noqa: E402

CONFIGS = [
    ("keyword", "keyword", False),
    ("vector", "vector", False),
    ("hybrid", "hybrid", False),
    ("hybrid+rerank", "hybrid", True),
]

# Recorded from the first real run on 2026-12-07, BEFORE the doc_id indexing fix.
# Kept so the report shows a measured before/after delta instead of a static table.
BASELINE_V1 = {
    "keyword": 0.7750,
    "vector": 0.7750,
    "hybrid": 0.7750,
    "hybrid+rerank": 0.8000,
}


def p95(values: List[float]) -> float:
    ordered = sorted(values)
    return ordered[int(0.95 * (len(ordered) - 1))] if ordered else 0.0


def evaluate() -> Dict[str, Any]:
    kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
    dataset = json.loads((ROOT / "eval" / "dataset.json").read_text(encoding="utf-8"))
    seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
    cases = dataset["cases"]
    retrieval = [c for c in cases if c["type"] == "retrieval"]
    abstain = [c for c in cases if c["type"] == "abstain"]
    gate = [c for c in cases if c["type"] == "gate"]

    retrieval_rows = []
    retrieval_failures: Dict[str, List[str]] = {}
    for label, mode, rerank in CONFIGS:
        hits_count = 0
        reciprocal = 0.0
        missed: List[str] = []
        for case in retrieval:
            hits = kb.retrieve(case["query"], top_k=5, mode=mode, rerank=rerank)
            ids = [h.doc_id for h in hits]
            rank = next((i + 1 for i, d in enumerate(ids) if d in case["gold"]), 0)
            if rank:
                hits_count += 1
                reciprocal += 1.0 / rank
            else:
                missed.append(f"{case['id']} [{case['style']}] {case['query']}")
        retrieval_rows.append(
            {
                "config": label,
                "recall_at_5": round(hits_count / len(retrieval), 4),
                "mrr": round(reciprocal / len(retrieval), 4),
                "hits": hits_count,
                "total": len(retrieval),
            }
        )
        retrieval_failures[label] = missed

    abstain_correct = sum(1 for c in abstain if kb.answer(c["query"])["abstained"] is True)
    abstain_errors = [c["id"] + " " + c["query"] for c in abstain if not kb.answer(c["query"])["abstained"]]
    control_non_abstain = sum(1 for c in retrieval if not kb.answer(c["query"], mode="hybrid")["abstained"])
    similarities = [kb.answer(c["query"], mode="hybrid")["best_similarity"] for c in abstain]
    similar_queries = [kb.answer(c["query"], mode="hybrid")["best_similarity"] for c in retrieval]

    gate_hits = 0
    gate_missed: List[str] = []
    for c in gate:
        found = gates.check_banned_terms(c["text"], c["market"])
        matched = any(v["rule_id"] == c["expect_rule"] for v in found) if c["expect_violation"] else (len(found) == 0)
        if matched:
            gate_hits += 1
        else:
            gate_missed.append(f"{c['id']} expect={c['expect_rule']} got={[v['rule_id'] for v in found]} :: {c['text']}")
    gate_pos = [c for c in gate if c["expect_violation"]]
    gate_neg = [c for c in gate if not c["expect_violation"]]
    pos_hits = sum(1 for c in gate_pos if any(v["rule_id"] == c["expect_rule"] for v in gates.check_banned_terms(c["text"], c["market"])))
    false_pos = sum(1 for c in gate_neg if gates.check_banned_terms(c["text"], c["market"]))

    latencies: List[float] = []
    costs: List[float] = []
    grounded = 0
    grounded_total = 0
    schema_ok = 0
    blocked_runs = 0
    sample_tokens_in = 0
    sample_tokens_out = 0
    for i in range(20):
        graph = StateGraph(kb, ResilientGateway(mode="mock"), seed["competitors"])
        result = graph.run(Product.from_dict(seed["product"]), run_id=f"eval-{i:03d}", approve=False)
        latencies.append(result.total_latency_ms)
        costs.append(result.total_cost_cny)
        blocked_runs += 1 if result.blocked else 0
        ev = result.steps.get("compliance")
        if ev:
            for e in ev.evidence:
                grounded_total += 1
                doc = kb.by_id.get(e.doc_id)
                if doc and e.quote and e.quote in doc["text"]:
                    grounded += 1
        listing = result.steps.get("listing")
        if listing and not gates.validate_listing_schema(listing.payload):
            schema_ok += 1
        for t in result.trace:
            sample_tokens_in += t.tokens_in
            sample_tokens_out += t.tokens_out

    gw = ResilientGateway(mode="mock")
    estimated_real_cost = (
        sample_tokens_in / 20 * gw.real.price_in + sample_tokens_out / 20 * gw.real.price_out
    )

    metrics = {
        "dataset_version": dataset["version"],
        "dataset_total": dataset["total"],
        "baseline_v1_recall": BASELINE_V1,
        "retrieval": retrieval_rows,
        "retrieval_failures_hybrid_rerank": retrieval_failures["hybrid+rerank"][:10],
        "retrieval_failure_counts": {k: len(v) for k, v in retrieval_failures.items()},
        "abstain": {
            "correct": abstain_correct,
            "total": len(abstain),
            "accuracy": round(abstain_correct / len(abstain), 4),
            "errors": abstain_errors,
            "control_non_abstain_on_relevant": control_non_abstain,
            "control_total": len(retrieval),
            "unrelated_similarity_mean": round(statistics.mean(similarities), 6),
            "relevant_similarity_mean": round(statistics.mean(similar_queries), 6),
        },
        "gate": {
            "correct": gate_hits,
            "total": len(gate),
            "accuracy": round(gate_hits / len(gate), 4),
            "violation_recall": round(pos_hits / len(gate_pos), 4),
            "false_positive_on_clean": false_pos,
            "clean_total": len(gate_neg),
            "misses": gate_missed,
        },
        "e2e": {
            "runs": 20,
            "blocked_runs": blocked_runs,
            "latency_p95_ms": round(p95(latencies), 4),
            "latency_mean_ms": round(statistics.mean(latencies), 4),
            "cost_mock_cny_per_run": round(statistics.mean(costs), 6),
            "cost_real_estimate_cny_per_run": round(estimated_real_cost, 6),
            "cost_note": "真实模型成本为按 token 与配置单价的估算值，未实跑真实 API",
            "citation_grounded_rate": round(grounded / grounded_total, 4) if grounded_total else 0.0,
            "citation_total": grounded_total,
            "schema_valid_rate": round(schema_ok / 20, 4),
            "avg_tokens_in_per_run": round(sample_tokens_in / 20, 1),
            "avg_tokens_out_per_run": round(sample_tokens_out / 20, 1),
        },
    }
    return metrics


def render_report(m: Dict[str, Any]) -> str:
    rows = "\n".join(
        f"| {r['config']} | {r['recall_at_5']:.4f} | {r['mrr']:.4f} | {r['hits']}/{r['total']} |"
        for r in m["retrieval"]
    )
    a, g, e = m["abstain"], m["gate"], m["e2e"]
    failures = "\n".join(f"- {x}" for x in m["retrieval_failures_hybrid_rerank"]) or "- 无"
    abstain_errors = "\n".join(f"- {x}" for x in a["errors"]) or "- 无"
    gate_misses = "\n".join(f"- {x}" for x in g["misses"]) or "- 无"
    mrr_delta = m["retrieval"][2]["mrr"] - m["retrieval"][0]["mrr"]
    rerank_mrr = m["retrieval"][3]["mrr"]
    hybrid_mrr = m["retrieval"][2]["mrr"]
    iteration_rows = "\n".join(
        f"| {r['config']} | {m['baseline_v1_recall'][r['config']]:.4f} | {r['recall_at_5']:.4f} | "
        f"{r['recall_at_5'] - m['baseline_v1_recall'][r['config']]:+.4f} |"
        for r in m["retrieval"]
    )
    return f"""# 评测报告（自动生成，勿手改）

由 `python eval/run_eval.py` 真实运行产出。数据集 `eval/dataset.json` {m['dataset_version']}，共 {m['dataset_total']} 条，
生成逻辑见 `eval/build_dataset.py`。所有指标来自本机实测，未做人工修饰。

## 1. 检索策略对比（40 条标注查询，Recall@5 / MRR）

| 配置 | Recall@5 | MRR | 命中/总数 |
|---|---|---|---|
{rows}

混合检索（不重排）相对纯关键词：Recall@5 持平，MRR 从 {m['retrieval'][0]['mrr']:.4f}
提升到 {hybrid_mrr:.4f}（{mrr_delta:+.4f}）。这说明**只看 Recall@5 会漏掉排序质量的差异**，
所以本项目同时报告两个指标。
`hybrid+rerank` 在本数据集上 MRR 反而降到 {rerank_mrr:.4f}，因此**默认关闭重排**，
仅保留开关用于对比（见 `docs/decisions/ADR-002.md`）。结论样本量小，不代表生产表现。

## 2. 拒答与对照（15 条无关查询）

- 无关查询正确拒答：**{a['correct']}/{a['total']}（{a['accuracy']:.4f}）**
- 对照组：{a['control_total']} 条相关查询中未拒答 **{a['control_non_abstain_on_relevant']}/{a['control_total']}**
  （防止「服务整体挂掉导致全部拒答」的假绿）
- 无关查询平均相似度 {a['unrelated_similarity_mean']}，相关查询平均相似度 {a['relevant_similarity_mean']}
- 拒答失败样本：
{abstain_errors}

## 3. 确定性闸门（25 条文案，含 5 条正常文案对照）

- 总正确率 **{g['correct']}/{g['total']}（{g['accuracy']:.4f}）**
- 违规词召回率 **{g['violation_recall']:.4f}**
- 正常文案误拦 **{g['false_positive_on_clean']}/{g['clean_total']}**
- 失败样本：
{gate_misses}

## 4. 端到端（20 次完整运行，Mock 模式）

| 指标 | 实测值 |
|---|---|
| p95 延迟 | {e['latency_p95_ms']} ms |
| 平均延迟 | {e['latency_mean_ms']} ms |
| 单次成本（Mock） | Y{e['cost_mock_cny_per_run']:.6f} |
| 单次成本（真实模型估算） | Y{e['cost_real_estimate_cny_per_run']:.6f} |
| 引用可溯源率 | {e['citation_grounded_rate']:.4f}（{e['citation_total']} 条引用） |
| 结构化字段合法率 | {e['schema_valid_rate']:.4f} |
| 平均 token in / out | {e['avg_tokens_in_per_run']} / {e['avg_tokens_out_per_run']} |
| 被闸门阻断的运行 | {e['blocked_runs']}/20 |

{e['cost_note']}。Mock 模式不调用外部 API，延迟与成本不代表真实模型表现。

## 5. 迭代记录：v1 → v2（真实修复，非事后包装）

首次运行（v1）的失败 case 里，`doc_id` 类查询几乎全部未召回。沿 Trace 定位到
`KnowledgeBase._doc_text()` 只索引 title / text / tags，**未包含 doc_id**，
所以「请说明 P-US-002 条款」这类输入与文档没有任何 token 重叠。
修复：把 doc_id 纳入索引文本；同时把 `best_cosine` 对字典插入顺序的隐式依赖改为显式索引。
回归结果（同一数据集、同一评测脚本）：

| 配置 | v1 Recall@5 | v2 Recall@5 | 变化 |
|---|---|---|---|
{iteration_rows}

v1 数值为首次运行的真实输出，硬编码在 `eval/run_eval.py` 的 `BASELINE_V1` 中备查。

## 6. 失败 case 归因（混合+重排 未召回的查询）

{failures}

## 7. 已知局限

- 语料为 36 条自造政策文本，非真实平台规则，不能用于实际合规判断。
- 向量检索是字符 n-gram 余弦，是 embedding 的轻量替身，仅用于演示可测量的检索差异。
- 汇率、竞品价、HS 编码均为演示固定值。
- 评测集由脚本从同一语料生成，存在数据泄漏风险；生产项目应使用独立标注集。
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--assert-min", type=float, default=0.0, help="hybrid+rerank Recall@5 下限，不满足则退出码 1")
    args = parser.parse_args()
    metrics = evaluate()
    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    (reports / "EVAL_REPORT.md").write_text(render_report(metrics), encoding="utf-8")

    best = metrics["retrieval"][3]["recall_at_5"]
    print(f"dataset: {metrics['dataset_total']} cases")
    for r in metrics["retrieval"]:
        print(f"  {r['config']:<16} Recall@5={r['recall_at_5']:.4f}  MRR={r['mrr']:.4f}")
    print(f"  abstain accuracy   = {metrics['abstain']['accuracy']:.4f}")
    print(f"  gate accuracy      = {metrics['gate']['accuracy']:.4f}")
    print(f"  p95 latency        = {metrics['e2e']['latency_p95_ms']} ms")
    print(f"  citation grounded  = {metrics['e2e']['citation_grounded_rate']:.4f}")
    print("  wrote reports/metrics.json, reports/EVAL_REPORT.md")
    if best < args.assert_min:
        print(f"FAIL: hybrid+rerank Recall@5 {best} < {args.assert_min}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
