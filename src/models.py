from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List


@dataclass
class Product:
    sku: str
    title: str
    category: str
    cost_cny: float
    target_market: str
    bullets: List[str] = field(default_factory=list)
    reviews: List[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, raw: Dict[str, Any]) -> "Product":
        return cls(
            sku=raw["sku"],
            title=raw["title"],
            category=raw["category"],
            cost_cny=float(raw["cost_cny"]),
            target_market=raw["target_market"],
            bullets=list(raw.get("bullets", [])),
            reviews=list(raw.get("reviews", [])),
        )


@dataclass
class Evidence:
    doc_id: str
    quote: str
    score: float
    channel: str


@dataclass
class StepResult:
    step: str
    status: str
    payload: Dict[str, Any] = field(default_factory=dict)
    evidence: List[Evidence] = field(default_factory=list)
    degraded: bool = False
    note: str = ""


@dataclass
class TraceEvent:
    seq: int
    ts: str
    step: str
    event: str
    detail: Dict[str, Any] = field(default_factory=dict)
    latency_ms: float = 0.0
    tokens_in: int = 0
    tokens_out: int = 0
    cost_cny: float = 0.0


@dataclass
class RunResult:
    run_id: str
    sku: str
    market: str
    steps: Dict[str, StepResult] = field(default_factory=dict)
    trace: List[TraceEvent] = field(default_factory=list)
    approved: bool = False
    blocked: bool = False
    degraded: bool = False
    total_cost_cny: float = 0.0
    total_latency_ms: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
