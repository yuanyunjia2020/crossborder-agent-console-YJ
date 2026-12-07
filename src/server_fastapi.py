from __future__ import annotations

"""可选的 FastAPI 接口适配器（平台版）。

领域层不变：AgentPlatform 是唯一的业务入口，本文件只替换接口适配层。
默认路径是零依赖的 src/server.py（Python 标准库）；本文件需要 requirements.txt。

启动：
    uvicorn src.server_fastapi:app --reload
"""

import json
from typing import Optional

try:
    from fastapi import FastAPI, HTTPException
    from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
    from pydantic import BaseModel
except ImportError as exc:  # pragma: no cover
    raise SystemExit("FastAPI not installed. Run: pip install -r requirements.txt") from exc

from .agent_platform import AgentPlatform
from .server import ROOT, run_pipeline

app = FastAPI(title="跨境智控运营平台", version="0.2.0")
PLATFORM = AgentPlatform()
WEB = ROOT / "web"
REPORTS = ROOT / "reports"


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    agent_id: Optional[str] = None


class ApproveRequest(BaseModel):
    task_id: str


@app.get("/")
def index() -> FileResponse:
    return FileResponse(WEB / "index.html", media_type="text/html; charset=utf-8")


@app.get("/offline_data.js")
def offline_data() -> FileResponse:
    return FileResponse(WEB / "offline_data.js", media_type="application/javascript; charset=utf-8")


@app.get("/api/health")
def health() -> JSONResponse:
    return JSONResponse({"status": "ok", "mode": PLATFORM.gateway.mode,
                         "engine": "fastapi", "platform": True})


@app.get("/api/agents")
def agents() -> JSONResponse:
    return JSONResponse({"agents": PLATFORM.agents()})


@app.get("/api/dashboard")
def dashboard() -> JSONResponse:
    return JSONResponse(PLATFORM.dashboard())


@app.get("/api/sessions")
def sessions() -> JSONResponse:
    return JSONResponse({"sessions": [PLATFORM.session_detail(s.id) for s in PLATFORM.sessions.values()]})


@app.get("/api/session")
def session(id: str = "") -> JSONResponse:
    return JSONResponse(PLATFORM.session_detail(id))


@app.get("/api/knowledge")
def knowledge(q: str = "") -> JSONResponse:
    return JSONResponse(PLATFORM.knowledge_search(q))


@app.get("/api/metrics")
def metrics() -> FileResponse:
    path = REPORTS / "metrics.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="run eval/run_eval.py first")
    return FileResponse(path, media_type="application/json; charset=utf-8")


@app.post("/api/chat")
def chat(req: ChatRequest) -> JSONResponse:
    return JSONResponse(PLATFORM.chat(req.message, session_id=req.session_id, agent_id=req.agent_id))


@app.post("/api/approve")
def approve(req: ApproveRequest) -> JSONResponse:
    return JSONResponse(PLATFORM.approve(req.task_id))


@app.post("/api/run")
def run(payload: dict) -> JSONResponse:
    """兼容旧版命令行流水线接口（显式状态图，一次运行）。"""
    try:
        return JSONResponse(run_pipeline(payload))
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/api/stream")
def stream(message: str = "帮我把这款保温杯上架到美国站",
           agent_id: Optional[str] = None) -> StreamingResponse:
    """回放一次真实 chat 的事件流；明确标注为 replay，不是实时生成。"""

    def generate():
        result = PLATFORM.chat(message, agent_id=agent_id)
        for ev in result["events"]:
            yield "event: " + ev["kind"] + "\ndata: " + json.dumps(ev, ensure_ascii=False) + "\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream; charset=utf-8")
