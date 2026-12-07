from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from .models import TraceEvent


class TraceWriter:
    """Append-only per-run trace. Also the single source of truth for cost."""

    def __init__(self, run_id: str) -> None:
        self.run_id = run_id
        self._events: List[TraceEvent] = []

    def emit(
        self,
        step: str,
        event: str,
        detail: Dict[str, Any] | None = None,
        latency_ms: float = 0.0,
        tokens_in: int = 0,
        tokens_out: int = 0,
        cost_cny: float = 0.0,
    ) -> TraceEvent:
        ev = TraceEvent(
            seq=len(self._events) + 1,
            ts=datetime.now().isoformat(timespec="milliseconds"),
            step=step,
            event=event,
            detail=detail or {},
            latency_ms=round(latency_ms, 3),
            tokens_in=tokens_in,
            tokens_out=tokens_out,
            cost_cny=round(cost_cny, 6),
        )
        self._events.append(ev)
        return ev

    @classmethod
    def from_events(cls, run_id: str, events: List[TraceEvent]) -> "TraceWriter":
        writer = cls(run_id)
        writer._events = list(events)
        return writer

    @property
    def events(self) -> List[TraceEvent]:
        return list(self._events)

    def total_cost(self) -> float:
        return round(sum(e.cost_cny for e in self._events), 6)

    def total_latency(self) -> float:
        return round(sum(e.latency_ms for e in self._events), 3)

    def to_json(self, path: str | Path) -> None:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(
                {
                    "run_id": self.run_id,
                    "total_cost_cny": self.total_cost(),
                    "events": [e.__dict__ for e in self._events],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

    def summary_lines(self) -> List[str]:
        lines = [f"run_id={self.run_id}", f"events={len(self._events)}", ""]
        for e in self._events:
            flag = " [DEGRADED]" if "degraded" in e.event else ""
            lines.append(
                f"  {e.seq:02d} {e.step:<12} {e.event:<24} "
                f"{e.latency_ms:>7.2f}ms  Y{e.cost_cny:.6f}{flag}"
            )
        return lines
