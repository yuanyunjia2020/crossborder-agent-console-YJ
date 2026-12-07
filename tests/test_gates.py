from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src import gates  # noqa: E402
from src.rag import KnowledgeBase  # noqa: E402


class TestGates(unittest.TestCase):
    def test_banned_term_is_detected_with_rule_id(self):
        found = gates.check_banned_terms("This is the best tumbler", "US")
        self.assertTrue(any(v["rule_id"] == "ADS-001" for v in found))

    def test_clean_listing_is_not_flagged_control(self):
        self.assertEqual([], gates.check_banned_terms("Stainless steel vacuum tumbler", "US"))

    def test_market_scoped_rule_has_positive_and_negative_control(self):
        self.assertTrue(gates.check_banned_terms("Hypoallergenic surface", "US"))
        self.assertFalse(
            any(v["rule_id"] == "US-001" for v in gates.check_banned_terms("Hypoallergenic surface", "EU"))
        )

    def test_fabricated_number_is_flagged(self):
        from src.models import Product

        p = Product("X", "cup", "drinkware", 10.0, "US", ["500ml 容量"], [])
        self.assertTrue(gates.check_grounded_numbers(p, "This cup holds 900ml easily"))
        self.assertFalse(gates.check_grounded_numbers(p, "This cup holds 500ml"))

    def test_schema_rejects_missing_field(self):
        self.assertTrue(gates.validate_listing_schema({"title": "A valid long title", "bullets": []}))

    def test_schema_accepts_valid_payload(self):
        self.assertEqual(
            [],
            gates.validate_listing_schema({"title": "A valid long title", "bullets": ["a"], "keywords": ["k"]}),
        )

    def test_every_rule_policy_id_exists_in_corpus(self):
        kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
        for term, rule_id, policy_id, scope in gates.BANNED_RULES:
            with self.subTest(rule=rule_id):
                self.assertIn(policy_id, kb.by_id)


class TestDatasetIntegrity(unittest.TestCase):
    def test_dataset_size_and_breakdown(self):
        data = json.loads((ROOT / "eval" / "dataset.json").read_text(encoding="utf-8"))
        self.assertEqual(80, data["total"])
        self.assertEqual({"retrieval": 40, "abstain": 15, "gate": 25}, data["breakdown"])

    def test_all_gold_ids_exist_in_corpus(self):
        kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
        data = json.loads((ROOT / "eval" / "dataset.json").read_text(encoding="utf-8"))
        for case in data["cases"]:
            if case["type"] == "retrieval":
                for gold in case["gold"]:
                    self.assertIn(gold, kb.by_id)


if __name__ == "__main__":
    unittest.main()
