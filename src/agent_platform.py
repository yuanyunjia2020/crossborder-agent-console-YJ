from __future__ import annotations

import json
import re
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from . import gates, tools
from .llm_gateway import ResilientGateway
from .models import Product
from .pipeline import _candidate_points
from .rag import KnowledgeBase

"""Multi-agent commerce platform layer.

This is the product surface sitting on top of the domain layer: agent registry,
intent routing, a planner for composite instructions, tool-call event streams,
sessions, and a human approval gate. Everything is deterministic in mock mode.
"""

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class AgentSpec:
    id: str
    name: str
    code: str
    badge: str
    description: str
    tool_names: List[str]
    prompts: List[str]
    accent: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "code": self.code,
            "badge": self.badge,
            "description": self.description,
            "tools": self.tool_names,
            "prompts": self.prompts,
            "accent": self.accent,
        }


AGENTS: List[AgentSpec] = [
    AgentSpec(
        "sourcing", "选品分析师", "SOURCING", "S",
        "从评论与竞品数据中挖掘卖点、痛点与差异化机会",
        ["review_mining", "competitor_scan"],
        ["分析这款保温杯的评论卖点", "竞品之间有什么差异化机会"],
        "blue",
    ),
    AgentSpec(
        "listing", "Listing 文案官", "LISTING", "L",
        "生成多语言标题、卖点与关键词，输出前做结构校验",
        ["generate_listing", "localize", "validate_schema"],
        ["生成美国站英文 Listing", "把标题本地化成日语"],
        "purple",
    ),
    AgentSpec(
        "compliance", "合规审查官", "COMPLIANCE", "C",
        "代码级闸门：禁用词、编造参数、政策引用；不把判定交给模型",
        ["check_banned_terms", "rag_lookup", "check_grounded_numbers"],
        ["审查文案：This is the best tumbler", "查一下 FDA approved 能不能写"],
        "teal",
    ),
    AgentSpec(
        "pricing", "定价策略师", "PRICING", "P",
        "按成本、运费、佣金与竞品带计算建议售价",
        ["suggest_price", "fx_rate", "hs_lookup"],
        ["给这款杯子算美国站建议价", "成本 38 元该怎么定价"],
        "amber",
    ),
    AgentSpec(
        "service", "客服主管", "SERVICE", "V",
        "生成多语言 FAQ 知识条目；写库需人工批准",
        ["faq_generate", "kb_write"],
        ["生成退换货 FAQ", "准备客服知识条目"],
        "coral",
    ),
]

AGENT_BY_ID = {a.id: a for a in AGENTS}

ROUTE_RULES: List[Tuple[str, str]] = [
    (r"合规|违规|禁售|审查|禁用词|能不能写|检查|审核|拒答|广告法", "compliance"),
    (r"评论|选品|卖点|竞品|差异化|洞察", "sourcing"),
    (r"文案|标题|描述|listing|翻译|多语言|本地化", "listing"),
    (r"定价|价格|售价|建议价|报价|汇率|成本|毛利", "pricing"),
    (r"客服|退货|退款|faq|问答|知识条目", "service"),
]

ORCHESTRATION_TRIGGERS = r"上架|全套|一键|全部|从头|完整|一条龙|帮我做|走一遍|协作|全流程"

DEFAULT_LISTING_TEXT = "Stainless steel vacuum tumbler with matte finish, 500ml capacity"


@dataclass
class Session:
    id: str
    title: str
    created_at: str
    messages: List[Dict[str, Any]] = field(default_factory=list)
    events: List[Dict[str, Any]] = field(default_factory=list)
    cost_cny: float = 0.0
    task_count: int = 0


class AgentPlatform:
    def __init__(self) -> None:
        self.kb = KnowledgeBase.load(ROOT / "knowledge" / "policies.json")
        seed = json.loads((ROOT / "knowledge" / "seed_data.json").read_text(encoding="utf-8"))
        self.seed = seed
        self.product = Product.from_dict(seed["product"])
        self.product_raw = {
            "sku": self.product.sku, "title": self.product.title,
            "category": self.product.category, "cost_cny": self.product.cost_cny,
            "target_market": self.product.target_market,
            "bullets": self.product.bullets, "reviews": self.product.reviews,
        }
        self.gateway = ResilientGateway(mode="mock")
        self.sessions: Dict[str, Session] = {}
        self.kb_entries: List[Dict[str, Any]] = []
        self.pending: Dict[str, Dict[str, Any]] = {}
        self.stats = {"tasks": 0, "blocked": 0, "citations": 0, "tool_calls": 0, "cost_cny": 0.0}

    # ---------- routing ----------

    @staticmethod
    def route(message: str, agent_id: Optional[str] = None) -> Tuple[List[str], str, bool]:
        if agent_id and agent_id in AGENT_BY_ID:
            return [agent_id], f"显式指定 Agent：{AGENT_BY_ID[agent_id].name}", False
        if re.search(ORCHESTRATION_TRIGGERS, message):
            return [a.id for a in AGENTS], "命中复合指令，编排器启动多 Agent 协作", True
        for pattern, target in ROUTE_RULES:
            if re.search(pattern, message, re.I):
                return [target], f"意图匹配「{pattern}」，路由到 {AGENT_BY_ID[target].name}", False
        return [a.id for a in AGENTS], "未匹配到单一意图，默认走全流程协作", True

    # ---------- helpers ----------

    @staticmethod
    def _extract_review_text(message: str) -> str:
        m = re.search(r"[:：]\s*(.+)$", message)
        if m:
            return m.group(1).strip()
        quoted = re.findall(r"[\"“'](.+?)[\"”']", message)
        if quoted:
            return quoted[0]
        if gates.check_banned_terms(message, "all"):
            return message
        return DEFAULT_LISTING_TEXT

    def _event(self, session: Session, agent: str, kind: str, title: str,
               detail: Dict[str, Any], latency_ms: float = 0.0, cost: float = 0.0) -> Dict[str, Any]:
        ev = {
            "seq": len(session.events) + 1,
            "ts": datetime.now().isoformat(timespec="milliseconds"),
            "session_id": session.id,
            "agent": agent,
            "kind": kind,
            "title": title,
            "detail": detail,
            "latency_ms": round(latency_ms, 3),
            "cost_cny": round(cost, 6),
        }
        session.events.append(ev)
        if kind == "tool_call":
            self.stats["tool_calls"] += 1
        return ev

    # ---------- agent executors ----------

    def _exec_sourcing(self, session: Session) -> Dict[str, Any]:
        started = time.perf_counter()
        candidates = _candidate_points(self.product)
        self._event(session, "sourcing", "tool_call", "review_mining",
                    {"tool": "review_mining", "reviews": len(self.product.reviews), "top_terms": candidates[:5]})
        result = self.gateway.generate("insight", {"product": self.product_raw, "candidates": candidates})
        payload = json.loads(result.text)
        competitors = self.seed["competitors"]
        self._event(session, "sourcing", "tool_call", "competitor_scan",
                    {"tool": "competitor_scan", "count": len(competitors),
                     "avg_price": round(sum(c["price_usd"] for c in competitors) / len(competitors), 2)})
        self._event(session, "sourcing", "agent_end", "选品结论已生成",
                    {"selling_points": payload["selling_points"][:5], "latency_ms": round((time.perf_counter() - started) * 1000, 3)})
        return {
            "reply": f"从 {len(self.product.reviews)} 条评论中提炼出 {len(payload['selling_points'])} 个高频卖点，竞品均价 {sum(c['price_usd'] for c in competitors)/len(competitors):.2f} USD。差异化机会集中在颜色规格与容量选择。",
            "cards": [{"type": "list", "title": "高频卖点", "items": payload["selling_points"][:5]},
                      {"type": "kv", "title": "选品概览", "items": [
                          {"k": "评论样本", "v": len(self.product.reviews)},
                          {"k": "竞品数", "v": len(competitors)},
                          {"k": "目标人群", "v": payload["audience"]}]}],
            "evidence": [],
        }

    def _exec_listing(self, session: Session) -> Dict[str, Any]:
        self._event(session, "listing", "tool_call", "generate_listing",
                    {"tool": "generate_listing", "market": self.product.target_market, "provider": "mock"})
        result = self.gateway.generate("listing", {"product": self.product_raw})
        payload = json.loads(result.text)
        errors = gates.validate_listing_schema(payload)
        self._event(session, "listing", "tool_call", "validate_schema",
                    {"tool": "validate_schema", "errors": errors, "passed": not errors})
        self._event(session, "listing", "agent_end", "Listing 草稿已生成",
                    {"lang": payload["lang"], "bullets": len(payload["bullets"])})
        return {
            "reply": f"已生成 {payload['lang']} 版本 Listing 草稿，结构校验{'通过' if not errors else '未通过'}。参数全部取自商品原始资料，未做数值推断。",
            "cards": [{"type": "kv", "title": "标题", "items": [{"k": payload["lang"], "v": payload["title"]}]},
                      {"type": "list", "title": "卖点 bullets", "items": payload["bullets"]},
                      {"type": "chips", "title": "后台关键词", "items": payload["keywords"]}],
            "evidence": [],
        }

    def _exec_compliance(self, session: Session, message: str) -> Dict[str, Any]:
        text = self._extract_review_text(message)
        self._event(session, "compliance", "tool_call", "check_banned_terms",
                    {"tool": "check_banned_terms", "text": text, "engine": "deterministic-code"})
        violations = gates.check_banned_terms(text, self.product.target_market)
        numbers = gates.check_grounded_numbers(self.product, text)
        focus = " ".join(v["term"] for v in violations[:2]) if violations else "绝对化用语 禁用词"
        query = f"{focus} {self.product.target_market} 政策 条款"
        answer = self.kb.answer(query, top_k=3, mode="hybrid")
        self._event(session, "compliance", "tool_call", "rag_lookup",
                    {"tool": "rag_lookup", "query": query, "hits": [e.doc_id for e in answer["evidence"]],
                     "abstained": answer["abstained"]})
        self._event(session, "compliance", "gate", "闸门判定",
                    {"violations": len(violations), "ungrounded_numbers": len(numbers),
                     "decision": "BLOCKED" if violations or numbers else "PASS"})
        if violations or numbers:
            self.stats["blocked"] += 1
        self.stats["citations"] += len(answer["evidence"])
        evidence = [e.__dict__ for e in answer["evidence"]]
        items = [{"k": v["rule_id"], "v": f"命中「{v['term']}」· 依据 {v['policy_id']}"} for v in violations]
        items += [{"k": "未落地参数", "v": f"编造数值：{n['claim']}"} for n in numbers]
        if not items:
            items = [{"k": "PASS", "v": "未命中禁用词，未发现编造参数"}]
        return {
            "reply": ("合规闸门拦截：" + f"发现 {len(violations)} 处违规词、{len(numbers)} 处编造参数，下游上架动作已终止。"
                      if (violations or numbers) else "合规闸门通过：未发现违规词或编造参数，文案可进入定价环节。")
                     + " 判定由代码执行，不由模型自评。",
            "cards": [{"type": "kv", "title": "审查结果 · " + ("BLOCKED" if violations or numbers else "PASS"), "items": items},
                      {"type": "list", "title": "引用政策条款", "items": [e["doc_id"] for e in evidence]}],
            "evidence": evidence,
        }

    def _exec_pricing(self, session: Session) -> Dict[str, Any]:
        self._event(session, "pricing", "tool_call", "suggest_price",
                    {"tool": "suggest_price", "cost_cny": self.product.cost_cny, "market": self.product.target_market})
        payload = tools.suggest_price(self.product, self.seed["competitors"])
        self._event(session, "pricing", "agent_end", "定价建议已生成",
                    {"suggested": payload["suggested_price"], "currency": payload["currency"]})
        return {
            "reply": f"建议售价 {payload['suggested_price']} {payload['currency']}：成本底线 {payload['floor_price']}，竞品均价 {payload['competitor_avg']}，取两者约束后的较小值。",
            "cards": [{"type": "kv", "title": "定价明细", "items": [
                {"k": "商品成本", "v": f"Y{payload['cost_cny']}"},
                {"k": "头程运费", "v": f"Y{payload['shipping_cny']}"},
                {"k": "平台佣金", "v": f"{payload['commission_rate']*100:.0f}%"},
                {"k": "成本底线价", "v": f"{payload['floor_price']} {payload['currency']}"},
                {"k": "竞品均价", "v": f"{payload['competitor_avg']} {payload['currency']}"},
                {"k": "建议售价", "v": f"{payload['suggested_price']} {payload['currency']}"},
                {"k": "HS 编码", "v": payload["hs_code"]}]}],
            "evidence": [],
        }

    def _exec_service(self, session: Session) -> Dict[str, Any]:
        self._event(session, "service", "tool_call", "faq_generate",
                    {"tool": "faq_generate", "provider": "mock"})
        result = self.gateway.generate("support", {"product": self.product_raw})
        payload = json.loads(result.text)
        task_id = uuid.uuid4().hex[:10]
        draft = payload["faq"]
        self.pending[task_id] = {"session_id": session.id, "faq": draft, "created_at": datetime.now().isoformat()}
        self._event(session, "service", "approval_required", "写操作等待人工批准",
                    {"tool": "kb_write", "effect": "写入客服知识库", "count": len(draft), "task_id": task_id})
        self._event(session, "service", "agent_end", "FAQ 草稿已生成（未写库）", {"count": len(draft)})
        return {
            "reply": f"已生成 {len(draft)} 条客服 FAQ 草稿。写入知识库属于有副作用的操作，需要人工批准——点右侧「批准写入」后才会真正落库。",
            "cards": [{"type": "list", "title": "FAQ 草稿", "items": [f"{i['q']} -> {i['a']}" for i in draft]}],
            "evidence": [],
            "pending_approval": {"task_id": task_id, "effect": "写入客服知识库", "count": len(draft)},
        }

    EXECUTORS = {
        "sourcing": "_exec_sourcing", "listing": "_exec_listing",
        "compliance": "_exec_compliance", "pricing": "_exec_pricing", "service": "_exec_service",
    }

    # ---------- public API ----------

    def chat(self, message: str, session_id: Optional[str] = None,
             agent_id: Optional[str] = None) -> Dict[str, Any]:
        sid = session_id or uuid.uuid4().hex[:10]
        session = self.sessions.get(sid)
        if session is None:
            session = Session(sid, message[:24], datetime.now().isoformat(timespec="seconds"))
            self.sessions[sid] = session
        started = time.perf_counter()
        start_index = len(session.events)
        plan, reason, orchestrated = self.route(message, agent_id)
        self._event(session, "orchestrator", "route", "意图路由",
                    {"message": message, "reason": reason, "plan": plan, "orchestrated": orchestrated})
        if orchestrated:
            self._event(session, "orchestrator", "plan", "生成执行计划",
                        {"steps": [f"{i+1}. {AGENT_BY_ID[a].name}" for i, a in enumerate(plan)]})

        session.messages.append({"role": "user", "content": message, "ts": datetime.now().isoformat(timespec="seconds")})
        reply_parts: List[str] = []
        all_cards: List[Dict[str, Any]] = []
        all_evidence: List[Dict[str, Any]] = []
        pending_approval = None
        blocked_at = None

        for aid in plan:
            self._event(session, aid, "agent_start", f"{AGENT_BY_ID[aid].name} 接手",
                        {"agent": aid, "tools": AGENT_BY_ID[aid].tool_names})
            fn = getattr(self, self.EXECUTORS[aid])
            out = fn(session, message) if aid == "compliance" else fn(session)
            reply_parts.append(f"[{AGENT_BY_ID[aid].name}] {out['reply']}")
            all_cards += out["cards"]
            all_evidence += out["evidence"]
            if out.get("pending_approval"):
                pending_approval = out["pending_approval"]
            card = out["cards"][0] if out["cards"] else {}
            if card.get("title", "").startswith("审查结果") and "BLOCKED" in card.get("title", ""):
                blocked_at = aid
                self._event(session, "orchestrator", "halt", "流程因闸门阻断而终止",
                            {"at": aid, "remaining": plan[plan.index(aid) + 1:]})
                break

        elapsed = (time.perf_counter() - started) * 1000
        cost = 0.0
        session.cost_cny = round(session.cost_cny + cost, 6)
        session.task_count += 1
        self.stats["tasks"] += 1
        self.stats["cost_cny"] = round(self.stats["cost_cny"] + cost, 6)
        self._event(session, "orchestrator", "result", "任务完成",
                    {"agents": len(plan), "elapsed_ms": round(elapsed, 3), "blocked_at": blocked_at},
                    latency_ms=elapsed)
        session.messages.append({"role": "assistant", "content": " ".join(reply_parts), "ts": datetime.now().isoformat(timespec="seconds")})

        return {
            "session_id": sid,
            "agent": AGENT_BY_ID[plan[0]].to_dict(),
            "agents_involved": [AGENT_BY_ID[a].to_dict() for a in plan],
            "route_reason": reason,
            "orchestrated": orchestrated,
            "plan": plan,
            "reply": "\n\n".join(reply_parts),
            "cards": all_cards,
            "evidence": all_evidence,
            "events": session.events[start_index:],
            "elapsed_ms": round(elapsed, 3),
            "cost_cny": cost,
            "blocked_at": blocked_at,
            "pending_approval": pending_approval,
            "degraded": self.gateway.mode != "mock",
        }

    def approve(self, task_id: str) -> Dict[str, Any]:
        task = self.pending.pop(task_id, None)
        if not task:
            return {"ok": False, "error": "task not found or already approved"}
        session = self.sessions[task["session_id"]]
        for item in task["faq"]:
            self.kb_entries.append({"task_id": task_id, **item, "approved_at": datetime.now().isoformat(timespec="seconds")})
        self._event(session, "service", "approval_granted", "人工批准，知识条目已写入",
                    {"task_id": task_id, "count": len(task["faq"]), "total_entries": len(self.kb_entries)})
        return {"ok": True, "task_id": task_id, "written": len(task["faq"]), "total_entries": len(self.kb_entries)}

    def knowledge_search(self, query: str) -> Dict[str, Any]:
        answer = self.kb.answer(query, top_k=6, mode="hybrid")
        return {
            "query": query,
            "abstained": answer["abstained"],
            "answer": answer["answer"],
            "results": [e.__dict__ for e in answer["evidence"]],
            "custom_entries": [e for e in self.kb_entries if query in json.dumps(e, ensure_ascii=False)][:5],
        }

    def dashboard(self) -> Dict[str, Any]:
        metrics_path = ROOT / "reports" / "metrics.json"
        metrics = json.loads(metrics_path.read_text(encoding="utf-8")) if metrics_path.exists() else {}
        return {
            "agents": len(AGENTS),
            "sessions": len(self.sessions),
            "tasks": self.stats["tasks"],
            "tool_calls": self.stats["tool_calls"],
            "blocked": self.stats["blocked"],
            "citations": self.stats["citations"],
            "kb_entries": len(self.kb_entries),
            "total_cost_cny": self.stats["cost_cny"],
            "mode": self.gateway.mode,
            "eval": metrics,
            "recent": [
                {"id": s.id, "title": s.title, "tasks": s.task_count, "events": len(s.events), "created_at": s.created_at}
                for s in list(self.sessions.values())[-6:][::-1]
            ],
        }

    def session_detail(self, sid: str) -> Dict[str, Any]:
        s = self.sessions.get(sid)
        if not s:
            return {"error": "session not found"}
        return {"id": s.id, "title": s.title, "messages": s.messages, "events": s.events, "cost_cny": s.cost_cny}

    def agents(self) -> List[Dict[str, Any]]:
        return [a.to_dict() for a in AGENTS]
