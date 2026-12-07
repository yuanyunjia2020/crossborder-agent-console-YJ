from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src import gates  # noqa: E402
from src.llm_gateway import ResilientGateway  # noqa: E402
from src.models import Product  # noqa: E402
from src.rag import KnowledgeBase  # noqa: E402
from src.state_graph import StateGraph  # noqa: E402


class TestEvalContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
        cls.data = json.loads((ROOT / "eval" / "dataset.json").read_text(encoding="utf-8"))

    def test_all_gate_cases_pass(self):
        """A weakened gate makes this assertion go red. It is not decorative."""
        for case in [c for c in self.data["cases"] if c["type"] == "gate"]:
            with self.subTest(case=case["id"]):
                found = gates.check_banned_terms(case["text"], case["market"])
                if case["expect_violation"]:
                    self.assertTrue(any(v["rule_id"] == case["expect_rule"] for v in found))
                else:
                    self.assertEqual([], found)

    def test_hybrid_recall_regression_guard(self):
        cases = [c for c in self.data["cases"] if c["type"] == "retrieval"]
        hits = 0
        for case in cases:
            ids = [h.doc_id for h in self.kb.retrieve(case["query"], top_k=5, mode="hybrid")]
            hits += 1 if any(g in ids for g in case["gold"]) else 0
        recall = hits / len(cases)
        self.assertGreaterEqual(recall, 0.90, f"hybrid recall regressed to {recall}")

    def test_negative_control_group_exists(self):
        """Without clean cases, a gate that rejects everything would still pass."""
        gate = [c for c in self.data["cases"] if c["type"] == "gate"]
        self.assertTrue(any(not c["expect_violation"] for c in gate))
        self.assertTrue(any(c["expect_violation"] for c in gate))

    def test_metrics_file_reflects_real_run(self):
        metrics = json.loads((ROOT / "reports" / "metrics.json").read_text(encoding="utf-8"))
        self.assertEqual(80, metrics["dataset_total"])
        self.assertEqual(4, len(metrics["retrieval"]))
        self.assertGreaterEqual(metrics["retrieval"][2]["recall_at_5"], 0.90)
        self.assertEqual(20, metrics["e2e"]["runs"])
        self.assertIn("baseline_v1_recall", metrics)

    def test_end_to_end_citations_are_grounded(self):
        seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), seed["competitors"])
        result = graph.run(Product.from_dict(seed["product"]), run_id="t-cites")
        evidence = result.steps["compliance"].evidence
        self.assertTrue(evidence)
        for e in evidence:
            self.assertIn(e.doc_id, self.kb.by_id)
            self.assertIn(e.quote, self.kb.by_id[e.doc_id]["text"])


if __name__ == "__main__":
    unittest.main()
