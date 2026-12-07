from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.llm_gateway import GatewayResult, ResilientGateway  # noqa: E402
from src.models import Product  # noqa: E402
from src.rag import KnowledgeBase  # noqa: E402
from src.state_graph import StateGraph  # noqa: E402


def load_fixture():
    kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
    seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
    return kb, Product.from_dict(seed["product"]), seed["competitors"]


class PoisonGateway:
    """Injects a violating listing to prove the code gate can actually block."""

    def generate(self, task, payload):
        if task == "listing":
            text = json.dumps(
                {"title": "The best tumbler ever made", "bullets": ["matte finish"], "keywords": ["cup"]},
                ensure_ascii=False,
            )
        elif task == "insight":
            text = json.dumps({"selling_points": ["matte"], "pain_points": [], "audience": "x", "summary": "x"})
        else:
            text = json.dumps({"faq": [{"q": "q", "a": "a", "policy_id": "P-CS-001"}]})
        return GatewayResult(text, 10, 10, 0.0, "poison-stub")


class TestStateGraph(unittest.TestCase):
    def setUp(self):
        self.kb, self.product, self.competitors = load_fixture()

    def test_happy_path_executes_five_nodes(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), self.competitors)
        result = graph.run(self.product, run_id="t-happy")
        self.assertEqual(["insight", "listing", "compliance", "pricing", "support"], list(result.steps))
        self.assertFalse(result.blocked)
        self.assertEqual("pending_approval", result.steps["support"].status)

    def test_violating_listing_blocks_downstream(self):
        graph = StateGraph(self.kb, PoisonGateway(), self.competitors)
        result = graph.run(self.product, run_id="t-poison")
        self.assertEqual("blocked", result.steps["compliance"].status)
        self.assertTrue(result.blocked)
        self.assertNotIn("pricing", result.steps, "blocked node must terminate the graph")
        self.assertTrue(result.steps["compliance"].payload["violations"])

    def test_approval_gate_prevents_side_effects(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), self.competitors)
        result = graph.run(self.product, run_id="t-no-approve", approve=False)
        self.assertEqual("pending_approval", result.steps["support"].status)
        self.assertEqual(0, len(graph.write_log))

    def test_approved_run_commits_side_effects(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), self.competitors)
        graph.run(self.product, run_id="t-approve", approve=True)
        self.assertEqual(2, len(graph.write_log))

    def test_idempotency_key_prevents_duplicate_writes(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), self.competitors)
        first = graph.run(self.product, run_id="t-idem", approve=True)
        second = graph.run(self.product, run_id="t-idem", approve=True)
        self.assertIs(first, second)
        self.assertEqual(2, len(graph.write_log), "same run_id must not duplicate side effects")

    def test_replay_is_read_only(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), self.competitors)
        result = graph.run(self.product, run_id="t-replay", approve=True)
        before = len(graph.write_log)
        grouped = StateGraph.replay(result.trace)
        self.assertIn("compliance", grouped)
        self.assertEqual(before, len(graph.write_log))

    def test_degradation_is_recorded_and_flow_completes(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="real"), self.competitors)
        result = graph.run(self.product, run_id="t-degrade")
        self.assertTrue(result.degraded)
        self.assertFalse(result.blocked)
        self.assertTrue(any(e.event == "llm_degraded" for e in result.trace))
        self.assertEqual(5, len(result.steps))

    def test_mock_mode_cost_is_zero(self):
        graph = StateGraph(self.kb, ResilientGateway(mode="mock"), self.competitors)
        result = graph.run(self.product, run_id="t-cost")
        self.assertEqual(0.0, result.total_cost_cny)


if __name__ == "__main__":
    unittest.main()
