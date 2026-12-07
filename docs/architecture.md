# 架构说明

## 一句话

两层能力叠加：**上层是「多 Agent 平台」**（Agent 注册表、意图路由、串行编排、会话、审批门、事件流），**下层是「确定性领域层」**（显式状态图、代码闸门、混合 RAG、LLM 网关、业务工具）。接口层可替换，领域层不依赖任何 HTTP 框架。

---

## 分层

```mermaid
flowchart TB
    subgraph Client[展示层]
        UI[单页工作台<br/>web/index.html · 6 视图]
        PRE[自包含离线页<br/>preview.html / docs/index.html]
        CLI[scripts/demo.py<br/>命令行流水线]
    end
    subgraph API[接口层 · 可替换]
        STD[stdlib HTTP<br/>src/server.py 默认]
        FA[FastAPI 适配器<br/>src/server_fastapi.py 可选]
    end
    subgraph Platform[平台层 · 多 Agent]
        REG[Agent 注册表<br/>5 个专职 Agent]
        ROUTE[意图路由<br/>规则优先 · 返回 reason]
        ORCH[编排器<br/>复合指令拆 5 步串行]
        SESS[会话 / 审批门 / 幂等]
        EV[事件流 Trace<br/>按任务隔离]
    end
    subgraph Core[领域层 · 确定性]
        SG[显式状态图<br/>5 节点 + 审批门]
        GATE[确定性闸门<br/>gates.py]
        RAG[混合 RAG<br/>BM25 + n-gram + RRF]
        GW[LLM 网关<br/>mock / real / 降级]
        TOOL[业务工具<br/>汇率 · 竞品 · HS]
    end
    subgraph Data[数据与证据]
        KB[36 条政策语料]
        DS[80 条版本化评测集]
        REP[reports/ 实测指标]
        SHOT[screenshots/ 实拍图]
    end
    UI --> STD
    PRE -.离线回放.-> UI
    CLI --> SG
    STD --> ROUTE
    FA --> ROUTE
    ROUTE --> REG
    ROUTE --> ORCH
    ORCH --> SESS
    ORCH --> SG
    SG --> GATE
    SG --> RAG
    SG --> GW
    SG --> TOOL
    SESS --> EV
    GATE --> EV
    RAG --> KB
    DS -.评测.-> RAG
    EV --> REP
    REP --> UI
    REP --> SHOT
```

领域层不依赖接口框架：`src/server.py`（标准库，默认、CI 使用）与 `src/server_fastapi.py`（可选、需 `requirements.txt`）只替换 HTTP 适配层，业务代码零改动。这是端口适配器布局的实际用途，不是目录装饰。

---

## 平台层：一次 chat 发生了什么

```mermaid
flowchart LR
    M[用户指令] --> R[意图路由<br/>规则优先匹配]
    R -->|单意图| P1[单 Agent 计划]
    R -->|复合指令 一键上架| P5[5 步串行计划]
    R -->|未匹配| P5
    P1 --> X[逐节点执行]
    P5 --> X
    X --> G{代码闸门}
    G -->|BLOCKED| H[Halt 事件<br/>终止下游]
    G -->|通过| W{有写操作?}
    W -->|是| A[生成 pending_approval<br/>等人工批准]
    W -->|否| E[事件流留痕]
    A -->|approve| KB[(写入知识库)]
    H --> E
    KB --> E
    E --> S[(session 持久化<br/>可回放)]
```

关键设计点：

1. **路由可解释**：`ROUTE_RULES` 是显式关键词规则表，返回 `route_reason`；兜底策略为全流程协作，不黑箱。
2. **编排是显式循环**：`plan` 是 Agent id 列表，逐节点执行；某节点返回 `审查结果 · BLOCKED` 时立即 `break` 并写 `Halt` 事件，剩余节点不执行。
3. **副作用要审批**：写知识库属于副作用，先产出 `pending_approval`（含 `task_id`），只有 `approve(task_id)` 才真正落库。
4. **事件按任务隔离**：`chat()` 用 `start_index = len(session.events)` 切片，返回值只含本次任务事件，避免上一条任务的事件混入看板。
5. **会话可回放**：`session_detail(id)` 返回完整消息与事件；`GET /api/stream` 是明确标注的 replay，不是实时生成。

`AgentPlatform` 是平台层唯一入口，`src/server.py` 与 `src/server_fastapi.py` 都只做 HTTP ↔ `AgentPlatform` 的映射。

---

## 主流程状态图（领域层）

```mermaid
stateDiagram-v2
    [*] --> insight
    insight --> listing
    listing --> compliance
    compliance --> pricing: 闸门通过
    compliance --> [*]: 闸门阻断
    pricing --> support
    support --> [*]: pending_approval / committed
    note right of compliance
        LLM 只产草稿
        违规词与编造参数由代码判定
        检索无依据则拒答
    end note
```

`blocked` 会终止图，下游节点不执行。写操作（客服知识条目）需要 `approve=True`；`run_id` 作为幂等键，重复提交不会重复写入。`StateGraph.replay()` 只从 Trace 重建视图，不重放副作用。

平台层的 5 步编排与领域层的 5 节点状态图是两套粒度：前者负责**谁来做、按什么顺序、何时停**，后者负责**单条流水线内部的转移与幂等**。`scripts/demo.py` 直接调用后者，便于脱离 HTTP 独立验证。

---

## 横切：评测与可观测

```mermaid
flowchart LR
    A[每步执行] --> B[TraceEvent]
    B --> C[耗时 / token / 成本]
    B --> D[引用与闸门结果]
    C --> E[reports/metrics.json]
    D --> E
    E --> F[EVAL_REPORT.md]
    F --> G[评测中心视图]
    B --> H[session.events]
    H --> I[任务记录 Trace 视图]
```

负面结论必须有对照组：断言「查不到他人数据 / 无关查询应拒答」时，同时验证「查得到自己的数据 / 相关查询未被拒答」，否则服务整体挂掉时断言会假绿。评测集里 40 条相关查询就是这个对照组。

---

## 目录

| 路径 | 职责 |
|---|---|
| `src/agent_platform.py` | ★ 平台层：Agent 注册 / 路由 / 编排 / 会话 / 审批 / 事件流 |
| `src/server.py` | ★ 默认接口适配器（标准库 HTTP，零依赖） |
| `src/server_fastapi.py` | 可选接口适配器（FastAPI） |
| `src/models.py` | 数据结构 |
| `src/gates.py` | 确定性闸门（不调用 LLM） |
| `src/rag.py` | 三种检索模式 + 拒答阈值 |
| `src/llm_gateway.py` | 模型网关与降级 |
| `src/tools.py` | 汇率、竞品、HS 编码 |
| `src/pipeline.py` | 五个节点实现 |
| `src/state_graph.py` | 显式状态图、幂等、审批、回放 |
| `src/trace.py` | 成本与事件留痕 |
| `web/index.html` | 单页工作台（6 视图：总览 / Agent / 工作台 / 任务 / 知识库 / 评测） |
| `web/preview.html`、`docs/index.html` | 自包含离线演示页 / GitHub Pages 入口 |
| `screenshots/` | 9 张真实浏览器实拍图 |
| `scripts/record_offline_demo.py` | 从 AgentPlatform 真实运行录制离线数据 |
| `scripts/demo.py` | 命令行跑一次状态图流水线 |
| `eval/`、`reports/` | 数据集生成、评测、实测指标与报告 |
| `tests/` | 28 条标准库单元测试 |

相关取舍见 [ADR-001](decisions/ADR-001.md)、[ADR-002](decisions/ADR-002.md)；逐步演示见 [DEMO_GUIDE.md](DEMO_GUIDE.md)。
