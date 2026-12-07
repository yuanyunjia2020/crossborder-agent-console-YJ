from __future__ import annotations

import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.agent_platform import AgentPlatform  # noqa: E402
from src.llm_gateway import ResilientGateway  # noqa: E402
from src.models import Product  # noqa: E402
from src.rag import KnowledgeBase  # noqa: E402
from src.state_graph import StateGraph  # noqa: E402

WEB = ROOT / "web"
REPORTS = ROOT / "reports"
PLATFORM = AgentPlatform()


def build_graph() -> StateGraph:
    kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
    seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
    return StateGraph(kb, ResilientGateway(mode=os.environ.get("LLM_MODE", "mock")), seed["competitors"])


def seed_product() -> Product:
    seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
    return Product.from_dict(seed["product"])


def run_pipeline(payload: dict | None = None) -> dict:
    payload = payload or {}
    product = Product.from_dict(payload["product"]) if "product" in payload else seed_product()
    result = build_graph().run(
        product, run_id=payload.get("run_id"), approve=bool(payload.get("approve", False))
    )
    return result.to_dict()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        sys.stderr.write("[http] " + (fmt % args) + "\n")

    def _send(self, status: int, body: bytes, ctype: str = "application/json; charset=utf-8") -> None:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj: dict, status: int = 200) -> None:
        self._send(status, json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def _file(self, path: Path, ctype: str) -> None:
        if not path.exists():
            self._json({"error": "not found", "path": str(path)}, 404)
            return
        self._send(200, path.read_bytes(), ctype)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        route, query = parsed.path, parse_qs(parsed.query)
        if route in ("/", "/index.html"):
            self._file(WEB / "index.html", "text/html; charset=utf-8")
        elif route == "/offline_data.js":
            self._file(WEB / "offline_data.js", "application/javascript; charset=utf-8")
        elif route == "/api/health":
            self._json({"status": "ok", "mode": PLATFORM.gateway.mode, "engine": "stdlib-http", "platform": True})
        elif route == "/api/agents":
            self._json({"agents": PLATFORM.agents()})
        elif route == "/api/dashboard":
            self._json(PLATFORM.dashboard())
        elif route == "/api/sessions":
            self._json({"sessions": [PLATFORM.session_detail(s.id) for s in PLATFORM.sessions.values()]})
        elif route == "/api/session":
            self._json(PLATFORM.session_detail(query.get("id", [""])[0]))
        elif route == "/api/knowledge":
            self._json(PLATFORM.knowledge_search(query.get("q", [""])[0]))
        elif route == "/api/metrics":
            self._file(REPORTS / "metrics.json", "application/json; charset=utf-8")
        elif route == "/api/trace":
            self._file(REPORTS / "demo_trace.json", "application/json; charset=utf-8")
        elif route == "/api/stream":
            self._stream(query)
        else:
            self._json({"error": "not found", "path": route}, 404)

    def _stream(self, query: dict) -> None:
        """Replays a recorded chat event stream. Labelled replay, not live generation."""
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        message = query.get("message", ["帮我把这款保温杯上架到美国站"])[0]
        agent_id = query.get("agent_id", [None])[0]
        result = PLATFORM.chat(message, agent_id=agent_id)
        for ev in result["events"]:
            chunk = "event: " + ev["kind"] + "\ndata: " + json.dumps(ev, ensure_ascii=False) + "\n\n"
            try:
                self.wfile.write(chunk.encode("utf-8"))
                self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                return
            time.sleep(0.03)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError) as exc:
            self._json({"error": "invalid json", "detail": str(exc)}, 400)
            return
        if parsed.path == "/api/chat":
            self._json(PLATFORM.chat(
                payload.get("message", ""),
                session_id=payload.get("session_id"),
                agent_id=payload.get("agent_id"),
            ))
        elif parsed.path == "/api/approve":
            self._json(PLATFORM.approve(payload.get("task_id", "")))
        elif parsed.path == "/api/run":
            self._json(run_pipeline(payload))
        else:
            self._json({"error": "not found", "path": parsed.path}, 404)


def main() -> None:
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"跨境智控运营平台 serving http://{host}:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
