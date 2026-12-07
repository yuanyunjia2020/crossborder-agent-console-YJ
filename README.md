# 跨境智控运营平台 · Crossborder Agent Console

![python](https://img.shields.io/badge/python-3.9%2B-blue)
![agents](https://img.shields.io/badge/agents-5-blueviolet)
![tests](https://img.shields.io/badge/tests-28%20passed-brightgreen)
![eval](https://img.shields.io/badge/eval-80%20cases-blue)
![screenshots](https://img.shields.io/badge/screenshots-9%20real-blue)
![demo](https://img.shields.io/badge/demo-zero%20key-green)
![license](https://img.shields.io/badge/license-MIT-lightgrey)

**一个能一直操作的多 Agent 电商运营平台，不是跑一次就结束的脚本。** 5 个专职 Agent、意图路由、串行编排、确定性合规闸门、人工审批门、全链路事件流、内置评测中心。输入一句业务指令，就能看到「路由 → 计划 → 工具调用 → 代码闸门 → 审批 → 留痕」的完整控制流。

> 面试演示项目（demo），不是生产系统。刻意不做聊天机器人：重点放在**可证伪的评测、可控的副作用、可解释的失败**。所有截图都是真实浏览器实拍，页面数字来自本机真实运行，非设计稿、非手写示例。

---

## 先看效果（9 张实拍截图）

<table>
<tr>
<td align="center"><b>01 总览看板</b><br><img src="screenshots/01-dashboard.png" width="430"></td>
<td align="center"><b>02 Agent 广场（5 个专职 Agent）</b><br><img src="screenshots/02-agents.png" width="430"></td>
</tr>
<tr>
<td align="center"><b>03 政策知识库检索</b><br><img src="screenshots/03-knowledge.png" width="430"></td>
<td align="center"><b>04 多 Agent 协作上架</b><br><img src="screenshots/04-orchestration.png" width="430"></td>
</tr>
<tr>
<td align="center"><b>05 合规闸门阻断</b><br><img src="screenshots/05-compliance-blocked.png" width="430"></td>
<td align="center"><b>06 人工审批待办</b><br><img src="screenshots/06-approval-pending.png" width="430"></td>
</tr>
<tr>
<td align="center"><b>07 审批通过</b><br><img src="screenshots/07-approval-granted.png" width="430"></td>
<td align="center"><b>08 任务记录 / Trace 回放</b><br><img src="screenshots/08-sessions-trace.png" width="430"></td>
</tr>
<tr>
<td align="center"><b>09 评测中心</b><br><img src="screenshots/09-eval.png" width="430"></td>
<td align="center">完整逐步操作见 <a href="docs/DEMO_GUIDE.md">docs/DEMO_GUIDE.md</a></td>
</tr>
</table>

---

## 30 秒跑起来（三种方式，都不需要 API key）

**方式一 · 双击就开**：打开 [`web/preview.html`](web/preview.html)。自包含单文件，内嵌一次真实平台运行的预录数据，离线可看、可直接发给面试官。

**方式二 · 可交互（推荐演示）**：

```bash
python -m src.server
# 浏览器打开 http://127.0.0.1:8000
```

只用 Python 标准库，**不需要 `pip install`**。启动后是一个可持续操作的工作台：发指令、切视图、批准写操作、回看 Trace。若本机有 Docker，也可 `docker compose up`。

**方式三 · 公开链接**：push 到 GitHub 后，在 `Settings → Pages → Build and deployment` 选 `main` 分支的 `/docs` 目录，即可拿到 `https://<用户名>.github.io/<仓库名>/`。[`docs/index.html`](docs/index.html) 已是同一份自包含页面，面试官不用 clone 也能打开。

> 静态演示数据由 `python scripts/record_offline_demo.py` 从 `AgentPlatform` 真实运行录制（6 段对话 / 4 次知识检索 / 6 个会话），不是手写的 fixture。

---

## 平台能力

| 能力 | 实现 | 代码位置 |
|---|---|---|
| Agent 注册表 | 5 个专职 Agent，各绑定工具集与示例指令 | `src/agent_platform.py` |
| 意图路由 | 关键词规则优先匹配，兜底全流程；返回 `route_reason` 可解释 | `src/agent_platform.py` |
| 多 Agent 编排 | 复合指令（如「一键上架」）拆成 5 步串行执行，任一步被闸门阻断立即 `Halt` | `src/agent_platform.py` |
| 会话与审批门 | 每次任务留 `session_id`；写知识库必须先 `approve`，未批准只出草稿 | `src/agent_platform.py` |
| 事件流 Trace | 路由 / 计划 / agent_start / tool_call / gate / halt / result 逐步留痕，按任务隔离 | `src/agent_platform.py` |
| 确定性闸门 | 违规词、编造参数、schema 校验由代码判定，不经过模型 | `src/gates.py` |
| 混合 RAG | BM25 + 字符 n-gram 向量 + RRF 融合，支持拒答与引用回查 | `src/rag.py` |
| 评测中心 | 80 条版本化用例、四组检索对比、硬回归阈值 | `eval/`、`reports/` |
| 接口可替换 | 同一领域层挂两个适配器：标准库（默认）/ FastAPI（可选） | `src/server.py`、`src/server_fastapi.py` |

**5 个 Agent**：选品分析师 → Listing 文案官 → 合规审查官 → 定价策略师 → 客服主管。

---

## 演示操作：照着点一遍（约 5 分钟）

| 步 | 操作 | 预期看到 | 截图 |
|---|---|---|---|
| 1 | 打开 `http://127.0.0.1:8000` | 总览看板：5 个 Agent、任务数、协作链路图、评测速览、最近任务表 | [01](screenshots/01-dashboard.png) |
| 2 | 点左侧「Agent 广场」 | 5 张 Agent 卡片（名称 / 职责 / 工具标签 / 试用按钮）+ 路由规则表 | [02](screenshots/02-agents.png) |
| 3 | 点「政策知识库」→ 检索「退换货 30 天 政策」 | 命中条款带 `doc_id`、检索通道与相关度分数 | [03](screenshots/03-knowledge.png) |
| 4 | 点「对话工作台」→「＋ 新建会话」→ 输入 `帮我把这款保温杯上架到美国站` → 发送 | 5 个 Agent 依次给出分段回复、结果卡片；右侧 5 步计划、22 条事件、待审批提示 | [04](screenshots/04-orchestration.png) |
| 5 | 「新建会话」→ `审查文案：This is the best tumbler` | **红色阻断横幅**：命中 `best`，审查结果 BLOCKED，3 条政策引用，下游节点未执行 | [05](screenshots/05-compliance-blocked.png) |
| 6 | 「新建会话」→ `生成退换货 FAQ` | 黄色「待批准写操作」横幅，右侧审批门高亮并显示「批准写入」按钮 | [06](screenshots/06-approval-pending.png) |
| 7 | 点「批准写入」 | 审批门变绿：`已批准，写入 2 条；知识库共 N 条` —— 状态变化可对照第 6 步 | [07](screenshots/07-approval-granted.png) |
| 8 | 点「任务记录」→ 任一「查看 Trace」 | 多行会话表格 + 展开的完整事件时间线（含 36 条事件的多 Agent 协作会话） | [08](screenshots/08-sessions-trace.png) |
| 9 | 点「评测中心」 | 80 条用例、四组检索 Recall@5 / MRR 对比、闸门 25/25、拒答对照组 | [09](screenshots/09-eval.png) |

可照抄的逐步说明、每张图的讲解词、以及「面试官会追问什么」见 [`docs/DEMO_GUIDE.md`](docs/DEMO_GUIDE.md)。

---

## 代码结构

```
crossborder-agent-console-YJ/
├── README.md                    门面：截图 / 演示步骤 / 上传指引
├── screenshots/                 9 张真实浏览器实拍图
├── src/
│   ├── agent_platform.py       ★ 平台层：Agent 注册 / 路由 / 编排 / 会话 / 审批 / 事件流
│   ├── server.py               ★ 默认接口适配器（Python 标准库 HTTP，零依赖）
│   ├── server_fastapi.py       可选接口适配器（需 pip install -r requirements.txt）
│   ├── models.py / gates.py    领域模型 / 确定性闸门
│   ├── rag.py                  三种检索模式 + 拒答阈值
│   ├── llm_gateway.py          LLM 网关（mock / real / 降级）
│   ├── tools.py / pipeline.py  业务工具 / 五个节点实现
│   ├── state_graph.py          显式状态图、幂等键、只读回放
│   └── trace.py                成本与事件留痕
├── web/
│   ├── index.html              ★ 单页工作台（6 个视图，源码版）
│   ├── offline_data.js         预录真实运行数据
│   └── preview.html            自包含离线演示页
├── docs/
│   ├── index.html              GitHub Pages 入口（与 preview.html 同源）
│   ├── DEMO_GUIDE.md           逐步演示操作手册
│   ├── PRODUCT_ROADMAP.md      ★ 产品化路线：从 demo 到公司可落地系统
│   ├── architecture.md         架构与 Mermaid 图
│   └── decisions/ADR-00*.md    架构决策记录
├── knowledge/                  36 条政策语料 + 示例商品数据
├── eval/                       数据集生成 + 评测脚本 + 指标定义
├── reports/                    实测指标与评测报告（脚本自动生成）
├── tests/                      28 条标准库单元测试
└── scripts/
    ├── demo.py                 命令行跑一次状态图流水线
    └── record_offline_demo.py  录制平台离线演示数据
```

### REST API（可直接 curl，接口层可替换）

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查，返回运行模式与引擎 |
| GET | `/api/agents` | 5 个 Agent 的注册表 |
| GET | `/api/dashboard` | 总览 KPI 与最近任务 |
| GET | `/api/sessions` / `/api/session?id=` | 会话列表 / 会话详情（含完整事件） |
| GET | `/api/knowledge?q=` | 混合检索，返回命中条款与引用 |
| GET | `/api/metrics` / `/api/trace` | 评测指标 / 预录 Trace |
| GET | `/api/stream?message=` | SSE 事件流回放（明确标注 replay） |
| POST | `/api/chat` | `{message, session_id?, agent_id?}` → 路由 + 编排 + 事件 |
| POST | `/api/approve` | `{task_id}` → 人工批准后写入知识库 |
| POST | `/api/run` | 兼容旧版：直接跑一次显式状态图流水线 |

示例：

```bash
curl -s -X POST http://127.0.0.1:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"审查文案：This is the best tumbler"}'
```

预期返回中包含 `"blocked_at": "compliance"`、3 条 `evidence`，以及只属于本次任务的 `events`。

---

## 凭什么不是「又一个聊天框」

| 抓手 | 证据 |
|---|---|
| 零密钥可跑 | Mock LLM + 自包含离线页；clone 下来不用装依赖、不用填 key |
| 可量化评测 | 80 条版本化数据集、四组检索对比、[评测报告](reports/EVAL_REPORT.md)，CI 设硬阈值 |
| 确定性闸门 | `src/gates.py`；违规判定不交给模型，25 条用例含 5 条正常文案对照组 |
| 显式状态图 | 转移表、审批门、幂等键、只读回放，见 [ADR-001](docs/decisions/ADR-001.md) |
| 事件可回放 | 每次任务按 `session_id` 留痕，任务记录页可逐步展开 |
| 降级与成本 | 网关失败回退确定性模板并标记 `degraded`；成本行写进评测报告 |
| 工程化门面 | CI 跑测试 + 评测 + 离线产物校验、Mermaid 图、ADR、失败模式章节、9 张实拍图 |

**核心判断**：能连追三层的项目才唬得住人 —— 为什么这么设计、怎么证明有效、挂了怎么办。每一项都对应一份可打开的证据。

---

## 架构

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
        REG[Agent 注册表 5 个]
        ROUTE[意图路由<br/>规则优先 · 可解释]
        ORCH[编排器<br/>复合指令拆 5 步]
        SESS[会话 / 审批门 / 幂等]
        EV[事件流 Trace]
    end
    subgraph Core[领域层 · 确定性]
        SG[显式状态图 5 节点]
        GATE[确定性闸门]
        RAG[混合 RAG BM25+n-gram+RRF]
        GW[LLM 网关 mock/real/降级]
        TOOL[业务工具 汇率/竞品/HS]
    end
    subgraph Data[数据与证据]
        KB[36 条政策语料]
        DS[80 条评测集]
        REP[reports 实测指标]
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
```

领域层不依赖接口框架：两个适配器只是替换 HTTP 层，业务代码零改动。完整说明见 [`docs/architecture.md`](docs/architecture.md)。

---

## 评测结果（实测，非手写）

数据集 `eval/dataset.json` v1 共 80 条：检索 40、拒答 15、闸门 25（含 5 条正常文案对照组）。

| 配置 | Recall@5 | MRR |
|---|---|---|
| keyword (BM25) | 0.9750 | 0.9333 |
| vector (字符 n-gram) | 0.9500 | 0.8363 |
| **hybrid（默认）** | **0.9750** | **0.9625** |
| hybrid + rerank | 0.9750 | 0.8958 |

- 无关查询正确拒答 **14/15**；对照组 40 条相关查询中 29 条未被拒答（排除服务整体失效造成的假绿）。
- 确定性闸门 **25/25**，违规词召回 **1.0000**，正常文案误拦 **0/5**。
- 引用可溯源率 **1.0000**（100 条引用均可回查原文），结构化字段合法率 **1.0000**。

**一次真实迭代**：v1 按条款编号检索全部失败 → 沿 Trace 定位到 `doc_id` 未进入索引文本 → 修复后 Recall@5 从 **0.7750 提升到 0.9750**，修复前后数字都保留在报告里。
**一次被数据推翻的设计**：重排使 MRR 从 0.9625 降到 0.8958，因此默认关闭（[ADR-002](docs/decisions/ADR-002.md)）。

| 模式 | 单次成本 | 说明 |
|---|---|---|
| Mock（默认） | ¥0.000000 | 不调用外部 API |
| 真实模型（估算） | ¥0.004764 | 按 579 in / 204 out token 与配置单价估算，**未实跑真实 API** |

完整数字、失败 case 归因与局限见 [`reports/EVAL_REPORT.md`](reports/EVAL_REPORT.md)。

---

## 失败模式（什么时候会坏）

1. **拒答阈值误判**：`MIN_COSINE=0.055` 由本数据集校准，仍有 1 条无关查询被误判为可答，已列为失败样本，未掩盖。
2. **重排过拟合**：手工加权重排降低 MRR，默认关闭；更大语料上结论可能反转。
3. **语料过期**：政策更新后旧条目仍在库里，回答会引用过时规则 —— 本项目没有版本淘汰机制。
4. **真实模型超时 / 限流**：网关回退到确定性模板并标记 `degraded`，流程不中断但文案质量下降。
5. **评测集数据泄漏**：查询由同一份语料脚本生成，指标偏乐观；生产项目应使用独立标注集。
6. **Mock 指标不代表生产**：亚毫秒级延迟与零成本仅说明链路可跑，不代表真实模型表现。

---

## 完整复现（命令 + 预期输出）

```bash
git clone <your-repo-url>
cd crossborder-ai-copilot

python eval/build_dataset.py                    # 预期：dataset v1 written: 80 cases
python eval/run_eval.py --assert-min 0.90       # 预期：hybrid Recall@5=0.9750，退出码 0
python -m unittest discover -s tests -v         # 预期：Ran 28 tests ... OK
python scripts/demo.py                          # 预期：5 个节点全 ok，18 条 Trace，0 写入
python scripts/record_offline_demo.py           # 预期：recorded 6 chats ... wrote preview.html / docs/index.html
python -m src.server                            # 预期：跨境智控运营平台 serving http://127.0.0.1:8000
```

`python scripts/demo.py` 只产出 `reports/demo_run.json` 与 `reports/demo_trace.json`；静态演示页统一由 `record_offline_demo.py` 生成，两脚本不再写同一批文件。

切换真实模型（可选，OpenAI 兼容协议，通义 / DeepSeek / OpenAI 均可）：

```bash
cp .env.example .env
# 填入 LLM_BASE_URL / LLM_API_KEY / LLM_MODEL，把 LLM_MODE 改为 real
```

可选 FastAPI 适配器：`pip install -r requirements.txt` 后 `uvicorn src.server_fastapi:app --reload`。**默认路径与 CI 都使用零依赖的标准库版本**；FastAPI 版与默认版路由对齐，但本机未安装 fastapi，仅通过语法编译检查，未实跑。

---

## 上传到 GitHub

```bash
cd crossborder-ai-copilot
git init
git add .
git commit -m "feat: 跨境智控运营平台 multi-agent platform (eval + trace + zero-key)"
git remote add origin https://github.com/yuanyunjia2020/crossborder-agent-console-YJ.git
git branch -M main
git push -u origin main
```

> 网页端先建一个**空仓库**（不要勾 README / LICENSE / .gitignore），否则 push 会冲突。

push 后：`Settings → Pages → main 分支 /docs` → 得到公开演示链接，可直接发给面试官。`screenshots/` 已一并提交，README 里的图片在 GitHub 上会直接显示。

---

## 面试讲解脚本

**30 秒**：「这是一个跨境电商多 Agent 工作台，5 个专职 Agent 由编排器按意图路由串起来。核心不是生成，是每一步都有引用、有代码闸门、有 Trace；写操作必须人工批准；配 80 条离线评测集和成本行，零密钥可跑。」

**3 分钟**：业务问题 → 架构（平台层 / 领域层 / 接口可替换）→ 现场发一条指令看事件流 → 合规拦截与审批门 → 评测对比与 v1→v2 修复 → 一次失败归因 → 诚实边界。

**高频追问**：

- 为什么不用 ReAct → 路径有限且含高风险写操作，路由 / 审批 / 恢复需要显式；模型只做字段抽取，判定在服务端。
- 怎么证明 RAG 改进有效 → 固定标注集、四组对比、同时报 Recall@5 与 MRR、给出失败 case。
- 检索不到怎么办 → 按相似度阈值拒答，明确返回「资料中未找到依据」，并用相关查询做对照组。
- 最严重的一次故障 → 按「现象 → Trace → 根因 → 修复 → 回归」讲 `doc_id` 未进索引那次，有修复前后数字。
- 换模型要改什么 → 只改网关配置；领域层不依赖具体模型，网关按 OpenAI 兼容协议抽象，可指向自建微调模型服务。

---

## 边界（不做什么）

不接真实平台 API、不做支付与多租户、不用真实商家数据、不放模型权重。汇率、竞品价、HS 编码与政策语料均为演示数据，**不能用于真实合规判断**。真实大模型未实跑，成本为按 token 估算。LLM 网关已抽象，可替换为自建微调模型服务，但权重与训练脚本不属于本仓库。

> 若要把这个 demo 做成公司可落地的系统，差距清单、三种成品形态、分期退出条件与责任边界见 [`docs/PRODUCT_ROADMAP.md`](docs/PRODUCT_ROADMAP.md)。该文档是**规划**，不是已实现功能。

---

## License

MIT · 详见 [LICENSE](LICENSE)
