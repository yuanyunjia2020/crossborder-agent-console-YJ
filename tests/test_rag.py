from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.rag import KnowledgeBase  # noqa: E402


class TestRetrieval(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")

    def test_doc_id_query_is_recallable_regression(self):
        """This assertion went red before the v1->v2 fix. It must stay green."""
        hits = self.kb.retrieve("请说明 P-US-002 条款", top_k=5, mode="hybrid")
        self.assertIn("P-US-002", [h.doc_id for h in hits])

    def test_every_quote_is_grounded_in_source_text(self):
        hits = self.kb.retrieve("保温杯 属性 容量", top_k=5, mode="hybrid")
        self.assertTrue(hits)
        for h in hits:
            with self.subTest(doc=h.doc_id):
                self.assertIn(h.doc_id, self.kb.by_id)
                self.assertTrue(h.quote)
                self.assertIn(h.quote, self.kb.by_id[h.doc_id]["text"])

    def test_unrelated_query_abstains_with_related_control(self):
        unrelated = self.kb.answer("明朝建立于哪一年")
        related = self.kb.answer("P-ADS-001 best 绝对化用语")
        self.assertTrue(unrelated["abstained"])
        self.assertFalse(related["abstained"], "control group: related query must not be refused")

    def test_all_modes_return_evidence_for_known_clause(self):
        for mode in ("keyword", "vector", "hybrid"):
            with self.subTest(mode=mode):
                hits = self.kb.retrieve("P-CS-001 退换货", top_k=5, mode=mode)
                self.assertTrue(hits)
                self.assertEqual(mode, hits[0].channel.split("+")[0])

    def test_paraphrase_recalled_by_hybrid(self):
        hits = self.kb.retrieve("买家多久内可以退货", top_k=5, mode="hybrid")
        self.assertIn("P-CS-001", [h.doc_id for h in hits])

    def test_unknown_mode_raises(self):
        with self.assertRaises(ValueError):
            self.kb.retrieve("x", mode="nonexistent")


if __name__ == "__main__":
    unittest.main()
