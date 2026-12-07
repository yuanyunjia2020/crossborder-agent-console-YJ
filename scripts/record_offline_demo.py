from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.agent_platform import AgentPlatform  # noqa: E402

"""Records a real platform session into a static, keyless offline bundle.

Used for:
  - web/offline_data.js  (fallback when the backend is not reachable)
  - web/preview.html     (self-contained single-file platform demo)
  - docs/index.html      (GitHub Pages: main branch /docs)
Everything written here comes from actual AgentPlatform runs, not fixtures.
"""

CHATS = [
    ("上架", "帮我把这款保温杯上架到美国站"),
    ("审查", "审查文案：This is the best tumbler"),
    ("建议价", "给这款杯子算美国站建议价"),
    ("评论", "分析这款保温杯的评论卖点"),
    ("FAQ", "生成退换货 FAQ"),
    ("Listing", "生成美国站英文 Listing"),
]

KNOWLEDGE_QUERIES = ["退换货 30 天 政策", "FDA approved 认证", "HS 编码 报关", "锂电池 空运"]


def main() -> None:
    platform = AgentPlatform()
    chats = []
    for key, message in CHATS:
        result = platform.chat(message)
        chats.append({"key": key, "message": message, "result": result})

    # Approve the first pending write so the dashboard shows a non-zero KB count.
    for entry in chats:
        pending = entry["result"].get("pending_approval")
        if pending:
            platform.approve(pending["task_id"])
            break

    knowledge = [platform.knowledge_search(q) for q in KNOWLEDGE_QUERIES]
    sessions = [platform.session_detail(s.id) for s in platform.sessions.values()]
    metrics_path = ROOT / "reports" / "metrics.json"
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))

    data = {
        "agents": platform.agents(),
        "dashboard": platform.dashboard(),
        "metrics": metrics,
        "sessions": sessions,
        "chats": chats,
        "knowledge": knowledge,
        "recorded_by": "scripts/record_offline_demo.py",
        "note": "预录自 AgentPlatform 真实运行；离线模式下为回放，不调用后端",
    }
    serialized = json.dumps(data, ensure_ascii=False, indent=2)
    web = ROOT / "web"
    (web / "offline_data.js").write_text(
        "window.OFFLINE_DATA = " + serialized + ";\n", encoding="utf-8"
    )

    html = (web / "index.html").read_text(encoding="utf-8")
    marker = '<script src="offline_data.js"></script>'
    if marker not in html:
        raise RuntimeError("index.html is missing the offline_data.js script tag")
    inline = "<script>window.OFFLINE_DATA = " + serialized.replace("</", "<\\/") + ";</script>"
    # The standalone page must never probe /api/health: it is meant to be
    # opened via file:// or served as a static asset with no backend at all.
    inline = inline.replace("<script>", "<script>window.__FORCE_OFFLINE__=true;")
    standalone = html.replace(marker, inline)
    (web / "preview.html").write_text(standalone, encoding="utf-8")
    (ROOT / "docs" / "index.html").write_text(standalone, encoding="utf-8")

    print(f"recorded {len(chats)} chats, {len(knowledge)} knowledge queries, {len(sessions)} sessions")
    print("  wrote web/offline_data.js, web/preview.html, docs/index.html")
    print(f"  dashboard: tasks={data['dashboard']['tasks']} "
          f"tool_calls={data['dashboard']['tool_calls']} "
          f"kb_entries={data['dashboard']['kb_entries']}")


if __name__ == "__main__":
    main()
