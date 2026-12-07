from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Tuple

from .models import Evidence

"""Hybrid retrieval with zero third-party dependencies.

Three modes are implemented so the eval can produce a real, falsifiable
comparison instead of a made-up table:
  keyword : BM25 over word tokens + Chinese bigrams
  vector  : character n-gram TF cosine (a small, honest stand-in for embeddings)
  hybrid  : reciprocal rank fusion of the two, optionally reranked
Abstention is decided by a single cosine threshold against the top document,
independent of the ranking mode, so the comparison stays fair.
"""

MIN_COSINE = 0.055
RRF_K = 60

_WORD = re.compile(r"[a-z0-9]+")
_CJK = re.compile(r"[\u4e00-\u9fff]+")


def tokenize(text: str) -> List[str]:
    lowered = text.lower()
    tokens = list(_WORD.findall(lowered))
    for block in _CJK.findall(lowered):
        if len(block) == 1:
            tokens.append(block)
        else:
            tokens.extend(block[i : i + 2] for i in range(len(block) - 1))
    return tokens


def ngrams(text: str) -> Counter:
    cleaned = re.sub(r"\s+", "", text.lower())
    grams = Counter()
    for size in (2, 3):
        for i in range(len(cleaned) - size + 1):
            grams[cleaned[i : i + size]] += 1
    return grams


def cosine(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    common = set(a) & set(b)
    dot = sum(a[k] * b[k] for k in common)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0


class KnowledgeBase:
    def __init__(self, docs: List[Dict[str, Any]]) -> None:
        self.docs = docs
        self.by_id = {d["doc_id"]: d for d in docs}
        self._index = {d["doc_id"]: i for i, d in enumerate(docs)}
        self._tokens = [Counter(tokenize(self._doc_text(d))) for d in docs]
        self._grams = [ngrams(self._doc_text(d)) for d in docs]
        self._avg_len = sum(sum(c.values()) for c in self._tokens) / max(1, len(docs))

    @staticmethod
    def _doc_text(doc: Dict[str, Any]) -> str:
        # doc_id must be indexed: buyers and auditors search by clause number.
        return " ".join(
            [doc["doc_id"], doc["title"], doc["text"], " ".join(doc.get("tags", []))]
        )

    @classmethod
    def load(cls, path: str | Path) -> "KnowledgeBase":
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(raw["docs"])

    def _bm25(self, query: str) -> List[Tuple[int, float]]:
        q = Counter(tokenize(query))
        scored: List[Tuple[int, float]] = []
        k1, b = 1.5, 0.75
        for i, doc_tokens in enumerate(self._tokens):
            dl = sum(doc_tokens.values()) or 1
            score = 0.0
            for term, qf in q.items():
                tf = doc_tokens.get(term, 0)
                if not tf:
                    continue
                df = sum(1 for t in self._tokens if term in t)
                idf = math.log(1 + (len(self.docs) - df + 0.5) / (df + 0.5))
                score += qf * idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / self._avg_len))
            if score > 0:
                scored.append((i, score))
        return sorted(scored, key=lambda x: -x[1])

    def _vector(self, query: str) -> List[Tuple[int, float]]:
        q = ngrams(query)
        scored = [(i, cosine(q, g)) for i, g in enumerate(self._grams)]
        return sorted([s for s in scored if s[1] > 0], key=lambda x: -x[1])

    def _hybrid(self, query: str, rerank: bool) -> List[Tuple[int, float]]:
        fused: Dict[int, float] = {}
        for rank, (i, _) in enumerate(self._bm25(query)):
            fused[i] = fused.get(i, 0.0) + 1.0 / (RRF_K + rank + 1)
        for rank, (i, _) in enumerate(self._vector(query)):
            fused[i] = fused.get(i, 0.0) + 1.0 / (RRF_K + rank + 1)
        results = list(fused.items())
        if rerank:
            q_tokens = set(tokenize(query))
            market = "US" if "us" in q_tokens or "美国" in query else ""
            boosted = []
            for i, base in results:
                doc = self.docs[i]
                bonus = 0.0
                if market and doc["market"] in (market, "all"):
                    bonus += 0.004
                if q_tokens & set(tokenize(" ".join(doc.get("tags", [])))):
                    bonus += 0.003
                if q_tokens & set(tokenize(doc["title"])):
                    bonus += 0.002
                boosted.append((i, base + bonus))
            results = boosted
        return sorted(results, key=lambda x: -x[1])

    def retrieve(
        self, query: str, top_k: int = 5, mode: str = "hybrid", rerank: bool = False
    ) -> List[Evidence]:
        if mode == "keyword":
            ranked = self._bm25(query)
        elif mode == "vector":
            ranked = self._vector(query)
        elif mode == "hybrid":
            ranked = self._hybrid(query, rerank=rerank)
        else:
            raise ValueError(f"unknown retrieval mode: {mode}")
        hits: List[Evidence] = []
        for i, score in ranked[:top_k]:
            doc = self.docs[i]
            hits.append(
                Evidence(
                    doc_id=doc["doc_id"],
                    quote=doc["text"][:120],
                    score=round(float(score), 6),
                    channel=mode + ("+rerank" if (mode == "hybrid" and rerank) else ""),
                )
            )
        return hits

    def best_cosine(self, query: str, hits: List[Evidence]) -> float:
        if not hits:
            return 0.0
        q = ngrams(query)
        return max(cosine(q, self._grams[self._index[h.doc_id]]) for h in hits)

    def answer(self, query: str, top_k: int = 5, mode: str = "hybrid") -> Dict[str, Any]:
        hits = self.retrieve(query, top_k=top_k, mode=mode)
        similarity = self.best_cosine(query, hits)
        if similarity < MIN_COSINE:
            return {
                "abstained": True,
                "answer": "资料中未找到依据（未检索到可引用的政策条款，已拒答而非生成）",
                "evidence": [],
                "best_similarity": round(similarity, 6),
            }
        return {
            "abstained": False,
            "answer": "依据以下政策条款生成：" + "；".join(h.doc_id for h in hits[:3]),
            "evidence": hits,
            "best_similarity": round(similarity, 6),
        }
