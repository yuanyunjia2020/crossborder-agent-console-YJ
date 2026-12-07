window.OFFLINE_DATA = {
  "agents": [
    {
      "id": "sourcing",
      "name": "选品分析师",
      "code": "SOURCING",
      "badge": "S",
      "description": "从评论与竞品数据中挖掘卖点、痛点与差异化机会",
      "tools": [
        "review_mining",
        "competitor_scan"
      ],
      "prompts": [
        "分析这款保温杯的评论卖点",
        "竞品之间有什么差异化机会"
      ],
      "accent": "blue"
    },
    {
      "id": "listing",
      "name": "Listing 文案官",
      "code": "LISTING",
      "badge": "L",
      "description": "生成多语言标题、卖点与关键词，输出前做结构校验",
      "tools": [
        "generate_listing",
        "localize",
        "validate_schema"
      ],
      "prompts": [
        "生成美国站英文 Listing",
        "把标题本地化成日语"
      ],
      "accent": "purple"
    },
    {
      "id": "compliance",
      "name": "合规审查官",
      "code": "COMPLIANCE",
      "badge": "C",
      "description": "代码级闸门：禁用词、编造参数、政策引用；不把判定交给模型",
      "tools": [
        "check_banned_terms",
        "rag_lookup",
        "check_grounded_numbers"
      ],
      "prompts": [
        "审查文案：This is the best tumbler",
        "查一下 FDA approved 能不能写"
      ],
      "accent": "teal"
    },
    {
      "id": "pricing",
      "name": "定价策略师",
      "code": "PRICING",
      "badge": "P",
      "description": "按成本、运费、佣金与竞品带计算建议售价",
      "tools": [
        "suggest_price",
        "fx_rate",
        "hs_lookup"
      ],
      "prompts": [
        "给这款杯子算美国站建议价",
        "成本 38 元该怎么定价"
      ],
      "accent": "amber"
    },
    {
      "id": "service",
      "name": "客服主管",
      "code": "SERVICE",
      "badge": "V",
      "description": "生成多语言 FAQ 知识条目；写库需人工批准",
      "tools": [
        "faq_generate",
        "kb_write"
      ],
      "prompts": [
        "生成退换货 FAQ",
        "准备客服知识条目"
      ],
      "accent": "coral"
    }
  ],
  "dashboard": {
    "agents": 5,
    "sessions": 6,
    "tasks": 6,
    "tool_calls": 16,
    "blocked": 1,
    "citations": 6,
    "kb_entries": 2,
    "total_cost_cny": 0.0,
    "mode": "mock",
    "eval": {
      "dataset_version": "v1",
      "dataset_total": 80,
      "baseline_v1_recall": {
        "keyword": 0.775,
        "vector": 0.775,
        "hybrid": 0.775,
        "hybrid+rerank": 0.8
      },
      "retrieval": [
        {
          "config": "keyword",
          "recall_at_5": 0.975,
          "mrr": 0.9333,
          "hits": 39,
          "total": 40
        },
        {
          "config": "vector",
          "recall_at_5": 0.95,
          "mrr": 0.8363,
          "hits": 38,
          "total": 40
        },
        {
          "config": "hybrid",
          "recall_at_5": 0.975,
          "mrr": 0.9625,
          "hits": 39,
          "total": 40
        },
        {
          "config": "hybrid+rerank",
          "recall_at_5": 0.975,
          "mrr": 0.8958,
          "hits": 39,
          "total": 40
        }
      ],
      "retrieval_failures_hybrid_rerank": [
        "R034 [paraphrase] 商品名最多能写多少字"
      ],
      "retrieval_failure_counts": {
        "keyword": 1,
        "vector": 2,
        "hybrid": 1,
        "hybrid+rerank": 1
      },
      "abstain": {
        "correct": 14,
        "total": 15,
        "accuracy": 0.9333,
        "errors": [
          "A007 Python 列表排序怎么写"
        ],
        "control_non_abstain_on_relevant": 33,
        "control_total": 40,
        "unrelated_similarity_mean": 0.006391,
        "relevant_similarity_mean": 0.261943
      },
      "gate": {
        "correct": 25,
        "total": 25,
        "accuracy": 1.0,
        "violation_recall": 1.0,
        "false_positive_on_clean": 0,
        "clean_total": 5,
        "misses": []
      },
      "e2e": {
        "runs": 20,
        "blocked_runs": 0,
        "latency_p95_ms": 0.095,
        "latency_mean_ms": 0.0677,
        "cost_mock_cny_per_run": 0.0,
        "cost_real_estimate_cny_per_run": 0.004764,
        "cost_note": "真实模型成本为按 token 与配置单价的估算值，未实跑真实 API",
        "citation_grounded_rate": 1.0,
        "citation_total": 100,
        "schema_valid_rate": 1.0,
        "avg_tokens_in_per_run": 579.0,
        "avg_tokens_out_per_run": 204.0
      }
    },
    "recent": [
      {
        "id": "8ead3da85a",
        "title": "生成美国站英文 Listing",
        "tasks": 1,
        "events": 6,
        "created_at": "2026-12-07T21:16:17"
      },
      {
        "id": "e454ef2f75",
        "title": "生成退换货 FAQ",
        "tasks": 1,
        "events": 6,
        "created_at": "2026-12-07T21:16:17"
      },
      {
        "id": "eea8cab3f5",
        "title": "分析这款保温杯的评论卖点",
        "tasks": 1,
        "events": 6,
        "created_at": "2026-12-07T21:16:17"
      },
      {
        "id": "496bfb3064",
        "title": "给这款杯子算美国站建议价",
        "tasks": 1,
        "events": 5,
        "created_at": "2026-12-07T21:16:17"
      },
      {
        "id": "f265a0e4d2",
        "title": "审查文案：This is the best tu",
        "tasks": 1,
        "events": 7,
        "created_at": "2026-12-07T21:16:17"
      },
      {
        "id": "a33b74dedc",
        "title": "帮我把这款保温杯上架到美国站",
        "tasks": 1,
        "events": 23,
        "created_at": "2026-12-07T21:16:17"
      }
    ]
  },
  "metrics": {
    "dataset_version": "v1",
    "dataset_total": 80,
    "baseline_v1_recall": {
      "keyword": 0.775,
      "vector": 0.775,
      "hybrid": 0.775,
      "hybrid+rerank": 0.8
    },
    "retrieval": [
      {
        "config": "keyword",
        "recall_at_5": 0.975,
        "mrr": 0.9333,
        "hits": 39,
        "total": 40
      },
      {
        "config": "vector",
        "recall_at_5": 0.95,
        "mrr": 0.8363,
        "hits": 38,
        "total": 40
      },
      {
        "config": "hybrid",
        "recall_at_5": 0.975,
        "mrr": 0.9625,
        "hits": 39,
        "total": 40
      },
      {
        "config": "hybrid+rerank",
        "recall_at_5": 0.975,
        "mrr": 0.8958,
        "hits": 39,
        "total": 40
      }
    ],
    "retrieval_failures_hybrid_rerank": [
      "R034 [paraphrase] 商品名最多能写多少字"
    ],
    "retrieval_failure_counts": {
      "keyword": 1,
      "vector": 2,
      "hybrid": 1,
      "hybrid+rerank": 1
    },
    "abstain": {
      "correct": 14,
      "total": 15,
      "accuracy": 0.9333,
      "errors": [
        "A007 Python 列表排序怎么写"
      ],
      "control_non_abstain_on_relevant": 33,
      "control_total": 40,
      "unrelated_similarity_mean": 0.006391,
      "relevant_similarity_mean": 0.261943
    },
    "gate": {
      "correct": 25,
      "total": 25,
      "accuracy": 1.0,
      "violation_recall": 1.0,
      "false_positive_on_clean": 0,
      "clean_total": 5,
      "misses": []
    },
    "e2e": {
      "runs": 20,
      "blocked_runs": 0,
      "latency_p95_ms": 0.095,
      "latency_mean_ms": 0.0677,
      "cost_mock_cny_per_run": 0.0,
      "cost_real_estimate_cny_per_run": 0.004764,
      "cost_note": "真实模型成本为按 token 与配置单价的估算值，未实跑真实 API",
      "citation_grounded_rate": 1.0,
      "citation_total": 100,
      "schema_valid_rate": 1.0,
      "avg_tokens_in_per_run": 579.0,
      "avg_tokens_out_per_run": 204.0
    }
  },
  "sessions": [
    {
      "id": "a33b74dedc",
      "title": "帮我把这款保温杯上架到美国站",
      "messages": [
        {
          "role": "user",
          "content": "帮我把这款保温杯上架到美国站",
          "ts": "2026-12-07T21:16:17"
        },
        {
          "role": "assistant",
          "content": "[选品分析师] 从 5 条评论中提炼出 5 个高频卖点，竞品均价 24.47 USD。差异化机会集中在颜色规格与容量选择。 [Listing 文案官] 已生成 en-US 版本 Listing 草稿，结构校验通过。参数全部取自商品原始资料，未做数值推断。 [合规审查官] 合规闸门通过：未发现违规词或编造参数，文案可进入定价环节。 判定由代码执行，不由模型自评。 [定价策略师] 建议售价 17.77 USD：成本底线 15.45，竞品均价 24.47，取两者约束后的较小值。 [客服主管] 已生成 2 条客服 FAQ 草稿。写入知识库属于有副作用的操作，需要人工批准——点右侧「批准写入」后才会真正落库。",
          "ts": "2026-12-07T21:16:17"
        }
      ],
      "events": [
        {
          "seq": 1,
          "ts": "2026-12-07T21:16:17.336",
          "session_id": "a33b74dedc",
          "agent": "orchestrator",
          "kind": "route",
          "title": "意图路由",
          "detail": {
            "message": "帮我把这款保温杯上架到美国站",
            "reason": "命中复合指令，编排器启动多 Agent 协作",
            "plan": [
              "sourcing",
              "listing",
              "compliance",
              "pricing",
              "service"
            ],
            "orchestrated": true
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 2,
          "ts": "2026-12-07T21:16:17.336",
          "session_id": "a33b74dedc",
          "agent": "orchestrator",
          "kind": "plan",
          "title": "生成执行计划",
          "detail": {
            "steps": [
              "1. 选品分析师",
              "2. Listing 文案官",
              "3. 合规审查官",
              "4. 定价策略师",
              "5. 客服主管"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 3,
          "ts": "2026-12-07T21:16:17.336",
          "session_id": "a33b74dedc",
          "agent": "sourcing",
          "kind": "agent_start",
          "title": "选品分析师 接手",
          "detail": {
            "agent": "sourcing",
            "tools": [
              "review_mining",
              "competitor_scan"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 4,
          "ts": "2026-12-07T21:16:17.337",
          "session_id": "a33b74dedc",
          "agent": "sourcing",
          "kind": "tool_call",
          "title": "review_mining",
          "detail": {
            "tool": "review_mining",
            "reviews": 5,
            "top_terms": [
              "keeps",
              "coffee",
              "hours",
              "matte",
              "finish"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 5,
          "ts": "2026-12-07T21:16:17.337",
          "session_id": "a33b74dedc",
          "agent": "sourcing",
          "kind": "tool_call",
          "title": "competitor_scan",
          "detail": {
            "tool": "competitor_scan",
            "count": 3,
            "avg_price": 24.47
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 6,
          "ts": "2026-12-07T21:16:17.337",
          "session_id": "a33b74dedc",
          "agent": "sourcing",
          "kind": "agent_end",
          "title": "选品结论已生成",
          "detail": {
            "selling_points": [
              "keeps",
              "coffee",
              "hours",
              "matte",
              "finish"
            ],
            "latency_ms": 1.89
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 7,
          "ts": "2026-12-07T21:16:17.337",
          "session_id": "a33b74dedc",
          "agent": "listing",
          "kind": "agent_start",
          "title": "Listing 文案官 接手",
          "detail": {
            "agent": "listing",
            "tools": [
              "generate_listing",
              "localize",
              "validate_schema"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 8,
          "ts": "2026-12-07T21:16:17.337",
          "session_id": "a33b74dedc",
          "agent": "listing",
          "kind": "tool_call",
          "title": "generate_listing",
          "detail": {
            "tool": "generate_listing",
            "market": "US",
            "provider": "mock"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 9,
          "ts": "2026-12-07T21:16:17.338",
          "session_id": "a33b74dedc",
          "agent": "listing",
          "kind": "tool_call",
          "title": "validate_schema",
          "detail": {
            "tool": "validate_schema",
            "errors": [],
            "passed": true
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 10,
          "ts": "2026-12-07T21:16:17.338",
          "session_id": "a33b74dedc",
          "agent": "listing",
          "kind": "agent_end",
          "title": "Listing 草稿已生成",
          "detail": {
            "lang": "en-US",
            "bullets": 5
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 11,
          "ts": "2026-12-07T21:16:17.338",
          "session_id": "a33b74dedc",
          "agent": "compliance",
          "kind": "agent_start",
          "title": "合规审查官 接手",
          "detail": {
            "agent": "compliance",
            "tools": [
              "check_banned_terms",
              "rag_lookup",
              "check_grounded_numbers"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 12,
          "ts": "2026-12-07T21:16:17.338",
          "session_id": "a33b74dedc",
          "agent": "compliance",
          "kind": "tool_call",
          "title": "check_banned_terms",
          "detail": {
            "tool": "check_banned_terms",
            "text": "Stainless steel vacuum tumbler with matte finish, 500ml capacity",
            "engine": "deterministic-code"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 13,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "compliance",
          "kind": "tool_call",
          "title": "rag_lookup",
          "detail": {
            "tool": "rag_lookup",
            "query": "绝对化用语 禁用词 US 政策 条款",
            "hits": [
              "P-ADS-001",
              "P-ADS-006",
              "P-ADS-008"
            ],
            "abstained": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 14,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "compliance",
          "kind": "gate",
          "title": "闸门判定",
          "detail": {
            "violations": 0,
            "ungrounded_numbers": 0,
            "decision": "PASS"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 15,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "pricing",
          "kind": "agent_start",
          "title": "定价策略师 接手",
          "detail": {
            "agent": "pricing",
            "tools": [
              "suggest_price",
              "fx_rate",
              "hs_lookup"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 16,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "pricing",
          "kind": "tool_call",
          "title": "suggest_price",
          "detail": {
            "tool": "suggest_price",
            "cost_cny": 38.0,
            "market": "US"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 17,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "pricing",
          "kind": "agent_end",
          "title": "定价建议已生成",
          "detail": {
            "suggested": 17.77,
            "currency": "USD"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 18,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "service",
          "kind": "agent_start",
          "title": "客服主管 接手",
          "detail": {
            "agent": "service",
            "tools": [
              "faq_generate",
              "kb_write"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 19,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "service",
          "kind": "tool_call",
          "title": "faq_generate",
          "detail": {
            "tool": "faq_generate",
            "provider": "mock"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 20,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "service",
          "kind": "approval_required",
          "title": "写操作等待人工批准",
          "detail": {
            "tool": "kb_write",
            "effect": "写入客服知识库",
            "count": 2,
            "task_id": "64e0e7ef92"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 21,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "service",
          "kind": "agent_end",
          "title": "FAQ 草稿已生成（未写库）",
          "detail": {
            "count": 2
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 22,
          "ts": "2026-12-07T21:16:17.339",
          "session_id": "a33b74dedc",
          "agent": "orchestrator",
          "kind": "result",
          "title": "任务完成",
          "detail": {
            "agents": 5,
            "elapsed_ms": 4.196,
            "blocked_at": null
          },
          "latency_ms": 4.196,
          "cost_cny": 0.0
        },
        {
          "seq": 23,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "a33b74dedc",
          "agent": "service",
          "kind": "approval_granted",
          "title": "人工批准，知识条目已写入",
          "detail": {
            "task_id": "64e0e7ef92",
            "count": 2,
            "total_entries": 2
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        }
      ],
      "cost_cny": 0.0
    },
    {
      "id": "f265a0e4d2",
      "title": "审查文案：This is the best tu",
      "messages": [
        {
          "role": "user",
          "content": "审查文案：This is the best tumbler",
          "ts": "2026-12-07T21:16:17"
        },
        {
          "role": "assistant",
          "content": "[合规审查官] 合规闸门拦截：发现 1 处违规词、0 处编造参数，下游上架动作已终止。 判定由代码执行，不由模型自评。",
          "ts": "2026-12-07T21:16:17"
        }
      ],
      "events": [
        {
          "seq": 1,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "orchestrator",
          "kind": "route",
          "title": "意图路由",
          "detail": {
            "message": "审查文案：This is the best tumbler",
            "reason": "意图匹配「合规|违规|禁售|审查|禁用词|能不能写|检查|审核|拒答|广告法」，路由到 合规审查官",
            "plan": [
              "compliance"
            ],
            "orchestrated": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 2,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "compliance",
          "kind": "agent_start",
          "title": "合规审查官 接手",
          "detail": {
            "agent": "compliance",
            "tools": [
              "check_banned_terms",
              "rag_lookup",
              "check_grounded_numbers"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 3,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "compliance",
          "kind": "tool_call",
          "title": "check_banned_terms",
          "detail": {
            "tool": "check_banned_terms",
            "text": "This is the best tumbler",
            "engine": "deterministic-code"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 4,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "compliance",
          "kind": "tool_call",
          "title": "rag_lookup",
          "detail": {
            "tool": "rag_lookup",
            "query": "best US 政策 条款",
            "hits": [
              "P-ADS-001",
              "P-US-002",
              "P-PLAT-003"
            ],
            "abstained": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 5,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "compliance",
          "kind": "gate",
          "title": "闸门判定",
          "detail": {
            "violations": 1,
            "ungrounded_numbers": 0,
            "decision": "BLOCKED"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 6,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "orchestrator",
          "kind": "halt",
          "title": "流程因闸门阻断而终止",
          "detail": {
            "at": "compliance",
            "remaining": []
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 7,
          "ts": "2026-12-07T21:16:17.340",
          "session_id": "f265a0e4d2",
          "agent": "orchestrator",
          "kind": "result",
          "title": "任务完成",
          "detail": {
            "agents": 1,
            "elapsed_ms": 0.957,
            "blocked_at": "compliance"
          },
          "latency_ms": 0.957,
          "cost_cny": 0.0
        }
      ],
      "cost_cny": 0.0
    },
    {
      "id": "496bfb3064",
      "title": "给这款杯子算美国站建议价",
      "messages": [
        {
          "role": "user",
          "content": "给这款杯子算美国站建议价",
          "ts": "2026-12-07T21:16:17"
        },
        {
          "role": "assistant",
          "content": "[定价策略师] 建议售价 17.77 USD：成本底线 15.45，竞品均价 24.47，取两者约束后的较小值。",
          "ts": "2026-12-07T21:16:17"
        }
      ],
      "events": [
        {
          "seq": 1,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "496bfb3064",
          "agent": "orchestrator",
          "kind": "route",
          "title": "意图路由",
          "detail": {
            "message": "给这款杯子算美国站建议价",
            "reason": "意图匹配「定价|价格|售价|建议价|报价|汇率|成本|毛利」，路由到 定价策略师",
            "plan": [
              "pricing"
            ],
            "orchestrated": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 2,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "496bfb3064",
          "agent": "pricing",
          "kind": "agent_start",
          "title": "定价策略师 接手",
          "detail": {
            "agent": "pricing",
            "tools": [
              "suggest_price",
              "fx_rate",
              "hs_lookup"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 3,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "496bfb3064",
          "agent": "pricing",
          "kind": "tool_call",
          "title": "suggest_price",
          "detail": {
            "tool": "suggest_price",
            "cost_cny": 38.0,
            "market": "US"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 4,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "496bfb3064",
          "agent": "pricing",
          "kind": "agent_end",
          "title": "定价建议已生成",
          "detail": {
            "suggested": 17.77,
            "currency": "USD"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 5,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "496bfb3064",
          "agent": "orchestrator",
          "kind": "result",
          "title": "任务完成",
          "detail": {
            "agents": 1,
            "elapsed_ms": 0.461,
            "blocked_at": null
          },
          "latency_ms": 0.461,
          "cost_cny": 0.0
        }
      ],
      "cost_cny": 0.0
    },
    {
      "id": "eea8cab3f5",
      "title": "分析这款保温杯的评论卖点",
      "messages": [
        {
          "role": "user",
          "content": "分析这款保温杯的评论卖点",
          "ts": "2026-12-07T21:16:17"
        },
        {
          "role": "assistant",
          "content": "[选品分析师] 从 5 条评论中提炼出 5 个高频卖点，竞品均价 24.47 USD。差异化机会集中在颜色规格与容量选择。",
          "ts": "2026-12-07T21:16:17"
        }
      ],
      "events": [
        {
          "seq": 1,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "eea8cab3f5",
          "agent": "orchestrator",
          "kind": "route",
          "title": "意图路由",
          "detail": {
            "message": "分析这款保温杯的评论卖点",
            "reason": "意图匹配「评论|选品|卖点|竞品|差异化|洞察」，路由到 选品分析师",
            "plan": [
              "sourcing"
            ],
            "orchestrated": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 2,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "eea8cab3f5",
          "agent": "sourcing",
          "kind": "agent_start",
          "title": "选品分析师 接手",
          "detail": {
            "agent": "sourcing",
            "tools": [
              "review_mining",
              "competitor_scan"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 3,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "eea8cab3f5",
          "agent": "sourcing",
          "kind": "tool_call",
          "title": "review_mining",
          "detail": {
            "tool": "review_mining",
            "reviews": 5,
            "top_terms": [
              "keeps",
              "coffee",
              "hours",
              "matte",
              "finish"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 4,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "eea8cab3f5",
          "agent": "sourcing",
          "kind": "tool_call",
          "title": "competitor_scan",
          "detail": {
            "tool": "competitor_scan",
            "count": 3,
            "avg_price": 24.47
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 5,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "eea8cab3f5",
          "agent": "sourcing",
          "kind": "agent_end",
          "title": "选品结论已生成",
          "detail": {
            "selling_points": [
              "keeps",
              "coffee",
              "hours",
              "matte",
              "finish"
            ],
            "latency_ms": 0.106
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 6,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "eea8cab3f5",
          "agent": "orchestrator",
          "kind": "result",
          "title": "任务完成",
          "detail": {
            "agents": 1,
            "elapsed_ms": 0.136,
            "blocked_at": null
          },
          "latency_ms": 0.136,
          "cost_cny": 0.0
        }
      ],
      "cost_cny": 0.0
    },
    {
      "id": "e454ef2f75",
      "title": "生成退换货 FAQ",
      "messages": [
        {
          "role": "user",
          "content": "生成退换货 FAQ",
          "ts": "2026-12-07T21:16:17"
        },
        {
          "role": "assistant",
          "content": "[客服主管] 已生成 2 条客服 FAQ 草稿。写入知识库属于有副作用的操作，需要人工批准——点右侧「批准写入」后才会真正落库。",
          "ts": "2026-12-07T21:16:17"
        }
      ],
      "events": [
        {
          "seq": 1,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "e454ef2f75",
          "agent": "orchestrator",
          "kind": "route",
          "title": "意图路由",
          "detail": {
            "message": "生成退换货 FAQ",
            "reason": "意图匹配「客服|退货|退款|faq|问答|知识条目」，路由到 客服主管",
            "plan": [
              "service"
            ],
            "orchestrated": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 2,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "e454ef2f75",
          "agent": "service",
          "kind": "agent_start",
          "title": "客服主管 接手",
          "detail": {
            "agent": "service",
            "tools": [
              "faq_generate",
              "kb_write"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 3,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "e454ef2f75",
          "agent": "service",
          "kind": "tool_call",
          "title": "faq_generate",
          "detail": {
            "tool": "faq_generate",
            "provider": "mock"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 4,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "e454ef2f75",
          "agent": "service",
          "kind": "approval_required",
          "title": "写操作等待人工批准",
          "detail": {
            "tool": "kb_write",
            "effect": "写入客服知识库",
            "count": 2,
            "task_id": "6081976191"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 5,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "e454ef2f75",
          "agent": "service",
          "kind": "agent_end",
          "title": "FAQ 草稿已生成（未写库）",
          "detail": {
            "count": 2
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 6,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "e454ef2f75",
          "agent": "orchestrator",
          "kind": "result",
          "title": "任务完成",
          "detail": {
            "agents": 1,
            "elapsed_ms": 0.129,
            "blocked_at": null
          },
          "latency_ms": 0.129,
          "cost_cny": 0.0
        }
      ],
      "cost_cny": 0.0
    },
    {
      "id": "8ead3da85a",
      "title": "生成美国站英文 Listing",
      "messages": [
        {
          "role": "user",
          "content": "生成美国站英文 Listing",
          "ts": "2026-12-07T21:16:17"
        },
        {
          "role": "assistant",
          "content": "[Listing 文案官] 已生成 en-US 版本 Listing 草稿，结构校验通过。参数全部取自商品原始资料，未做数值推断。",
          "ts": "2026-12-07T21:16:17"
        }
      ],
      "events": [
        {
          "seq": 1,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "8ead3da85a",
          "agent": "orchestrator",
          "kind": "route",
          "title": "意图路由",
          "detail": {
            "message": "生成美国站英文 Listing",
            "reason": "意图匹配「文案|标题|描述|listing|翻译|多语言|本地化」，路由到 Listing 文案官",
            "plan": [
              "listing"
            ],
            "orchestrated": false
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 2,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "8ead3da85a",
          "agent": "listing",
          "kind": "agent_start",
          "title": "Listing 文案官 接手",
          "detail": {
            "agent": "listing",
            "tools": [
              "generate_listing",
              "localize",
              "validate_schema"
            ]
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 3,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "8ead3da85a",
          "agent": "listing",
          "kind": "tool_call",
          "title": "generate_listing",
          "detail": {
            "tool": "generate_listing",
            "market": "US",
            "provider": "mock"
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 4,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "8ead3da85a",
          "agent": "listing",
          "kind": "tool_call",
          "title": "validate_schema",
          "detail": {
            "tool": "validate_schema",
            "errors": [],
            "passed": true
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 5,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "8ead3da85a",
          "agent": "listing",
          "kind": "agent_end",
          "title": "Listing 草稿已生成",
          "detail": {
            "lang": "en-US",
            "bullets": 5
          },
          "latency_ms": 0.0,
          "cost_cny": 0.0
        },
        {
          "seq": 6,
          "ts": "2026-12-07T21:16:17.341",
          "session_id": "8ead3da85a",
          "agent": "orchestrator",
          "kind": "result",
          "title": "任务完成",
          "detail": {
            "agents": 1,
            "elapsed_ms": 0.081,
            "blocked_at": null
          },
          "latency_ms": 0.081,
          "cost_cny": 0.0
        }
      ],
      "cost_cny": 0.0
    }
  ],
  "chats": [
    {
      "key": "上架",
      "message": "帮我把这款保温杯上架到美国站",
      "result": {
        "session_id": "a33b74dedc",
        "agent": {
          "id": "sourcing",
          "name": "选品分析师",
          "code": "SOURCING",
          "badge": "S",
          "description": "从评论与竞品数据中挖掘卖点、痛点与差异化机会",
          "tools": [
            "review_mining",
            "competitor_scan"
          ],
          "prompts": [
            "分析这款保温杯的评论卖点",
            "竞品之间有什么差异化机会"
          ],
          "accent": "blue"
        },
        "agents_involved": [
          {
            "id": "sourcing",
            "name": "选品分析师",
            "code": "SOURCING",
            "badge": "S",
            "description": "从评论与竞品数据中挖掘卖点、痛点与差异化机会",
            "tools": [
              "review_mining",
              "competitor_scan"
            ],
            "prompts": [
              "分析这款保温杯的评论卖点",
              "竞品之间有什么差异化机会"
            ],
            "accent": "blue"
          },
          {
            "id": "listing",
            "name": "Listing 文案官",
            "code": "LISTING",
            "badge": "L",
            "description": "生成多语言标题、卖点与关键词，输出前做结构校验",
            "tools": [
              "generate_listing",
              "localize",
              "validate_schema"
            ],
            "prompts": [
              "生成美国站英文 Listing",
              "把标题本地化成日语"
            ],
            "accent": "purple"
          },
          {
            "id": "compliance",
            "name": "合规审查官",
            "code": "COMPLIANCE",
            "badge": "C",
            "description": "代码级闸门：禁用词、编造参数、政策引用；不把判定交给模型",
            "tools": [
              "check_banned_terms",
              "rag_lookup",
              "check_grounded_numbers"
            ],
            "prompts": [
              "审查文案：This is the best tumbler",
              "查一下 FDA approved 能不能写"
            ],
            "accent": "teal"
          },
          {
            "id": "pricing",
            "name": "定价策略师",
            "code": "PRICING",
            "badge": "P",
            "description": "按成本、运费、佣金与竞品带计算建议售价",
            "tools": [
              "suggest_price",
              "fx_rate",
              "hs_lookup"
            ],
            "prompts": [
              "给这款杯子算美国站建议价",
              "成本 38 元该怎么定价"
            ],
            "accent": "amber"
          },
          {
            "id": "service",
            "name": "客服主管",
            "code": "SERVICE",
            "badge": "V",
            "description": "生成多语言 FAQ 知识条目；写库需人工批准",
            "tools": [
              "faq_generate",
              "kb_write"
            ],
            "prompts": [
              "生成退换货 FAQ",
              "准备客服知识条目"
            ],
            "accent": "coral"
          }
        ],
        "route_reason": "命中复合指令，编排器启动多 Agent 协作",
        "orchestrated": true,
        "plan": [
          "sourcing",
          "listing",
          "compliance",
          "pricing",
          "service"
        ],
        "reply": "[选品分析师] 从 5 条评论中提炼出 5 个高频卖点，竞品均价 24.47 USD。差异化机会集中在颜色规格与容量选择。\n\n[Listing 文案官] 已生成 en-US 版本 Listing 草稿，结构校验通过。参数全部取自商品原始资料，未做数值推断。\n\n[合规审查官] 合规闸门通过：未发现违规词或编造参数，文案可进入定价环节。 判定由代码执行，不由模型自评。\n\n[定价策略师] 建议售价 17.77 USD：成本底线 15.45，竞品均价 24.47，取两者约束后的较小值。\n\n[客服主管] 已生成 2 条客服 FAQ 草稿。写入知识库属于有副作用的操作，需要人工批准——点右侧「批准写入」后才会真正落库。",
        "cards": [
          {
            "type": "list",
            "title": "高频卖点",
            "items": [
              "keeps",
              "coffee",
              "hours",
              "matte",
              "finish"
            ]
          },
          {
            "type": "kv",
            "title": "选品概览",
            "items": [
              {
                "k": "评论样本",
                "v": 5
              },
              {
                "k": "竞品数",
                "v": 3
              },
              {
                "k": "目标人群",
                "v": "通勤与户外饮用人群"
              }
            ]
          },
          {
            "type": "kv",
            "title": "标题",
            "items": [
              {
                "k": "en-US",
                "v": "Stainless Steel Vacuum Insulated Tumbler | 不锈钢真空保温杯 500ml 哑光黑"
              }
            ]
          },
          {
            "type": "list",
            "title": "卖点 bullets",
            "items": [
              "500ml 容量",
              "304 不锈钢内胆",
              "真空断热结构",
              "哑光黑防指纹涂层",
              "可拆洗杯盖"
            ]
          },
          {
            "type": "chips",
            "title": "后台关键词",
            "items": [
              "vacuum insulated",
              "stainless steel",
              "commute",
              "leak resistant"
            ]
          },
          {
            "type": "kv",
            "title": "审查结果 · PASS",
            "items": [
              {
                "k": "PASS",
                "v": "未命中禁用词，未发现编造参数"
              }
            ]
          },
          {
            "type": "list",
            "title": "引用政策条款",
            "items": [
              "P-ADS-001",
              "P-ADS-006",
              "P-ADS-008"
            ]
          },
          {
            "type": "kv",
            "title": "定价明细",
            "items": [
              {
                "k": "商品成本",
                "v": "Y38.0"
              },
              {
                "k": "头程运费",
                "v": "Y18.0"
              },
              {
                "k": "平台佣金",
                "v": "15%"
              },
              {
                "k": "成本底线价",
                "v": "15.45 USD"
              },
              {
                "k": "竞品均价",
                "v": "24.47 USD"
              },
              {
                "k": "建议售价",
                "v": "17.77 USD"
              },
              {
                "k": "HS 编码",
                "v": "9617.00"
              }
            ]
          },
          {
            "type": "list",
            "title": "FAQ 草稿",
            "items": [
              "是否支持退换货 -> 依据 P-CS-001，签收后 30 天内可申请。",
              "材质与容量 -> 依据 P-CAT-001，需展示容量与材质属性。"
            ]
          }
        ],
        "evidence": [
          {
            "doc_id": "P-ADS-001",
            "quote": "商品标题与描述不得使用 best、最好的、最顶级等绝对化最高级表述。Deck: absolute superlatives such as best are prohibited in listings.",
            "score": 0.032522,
            "channel": "hybrid"
          },
          {
            "doc_id": "P-ADS-006",
            "quote": "中文文案中的 最 字用于最高级比较时属于违规绝对化用语，需改为客观描述。",
            "score": 0.032522,
            "channel": "hybrid"
          },
          {
            "doc_id": "P-ADS-008",
            "quote": "绝对、永久、永不 等无条件承诺属于高风险表述，应替换为带条件限制的说明。",
            "score": 0.031746,
            "channel": "hybrid"
          }
        ],
        "events": [
          {
            "seq": 1,
            "ts": "2026-12-07T21:16:17.336",
            "session_id": "a33b74dedc",
            "agent": "orchestrator",
            "kind": "route",
            "title": "意图路由",
            "detail": {
              "message": "帮我把这款保温杯上架到美国站",
              "reason": "命中复合指令，编排器启动多 Agent 协作",
              "plan": [
                "sourcing",
                "listing",
                "compliance",
                "pricing",
                "service"
              ],
              "orchestrated": true
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 2,
            "ts": "2026-12-07T21:16:17.336",
            "session_id": "a33b74dedc",
            "agent": "orchestrator",
            "kind": "plan",
            "title": "生成执行计划",
            "detail": {
              "steps": [
                "1. 选品分析师",
                "2. Listing 文案官",
                "3. 合规审查官",
                "4. 定价策略师",
                "5. 客服主管"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 3,
            "ts": "2026-12-07T21:16:17.336",
            "session_id": "a33b74dedc",
            "agent": "sourcing",
            "kind": "agent_start",
            "title": "选品分析师 接手",
            "detail": {
              "agent": "sourcing",
              "tools": [
                "review_mining",
                "competitor_scan"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 4,
            "ts": "2026-12-07T21:16:17.337",
            "session_id": "a33b74dedc",
            "agent": "sourcing",
            "kind": "tool_call",
            "title": "review_mining",
            "detail": {
              "tool": "review_mining",
              "reviews": 5,
              "top_terms": [
                "keeps",
                "coffee",
                "hours",
                "matte",
                "finish"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 5,
            "ts": "2026-12-07T21:16:17.337",
            "session_id": "a33b74dedc",
            "agent": "sourcing",
            "kind": "tool_call",
            "title": "competitor_scan",
            "detail": {
              "tool": "competitor_scan",
              "count": 3,
              "avg_price": 24.47
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 6,
            "ts": "2026-12-07T21:16:17.337",
            "session_id": "a33b74dedc",
            "agent": "sourcing",
            "kind": "agent_end",
            "title": "选品结论已生成",
            "detail": {
              "selling_points": [
                "keeps",
                "coffee",
                "hours",
                "matte",
                "finish"
              ],
              "latency_ms": 1.89
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 7,
            "ts": "2026-12-07T21:16:17.337",
            "session_id": "a33b74dedc",
            "agent": "listing",
            "kind": "agent_start",
            "title": "Listing 文案官 接手",
            "detail": {
              "agent": "listing",
              "tools": [
                "generate_listing",
                "localize",
                "validate_schema"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 8,
            "ts": "2026-12-07T21:16:17.337",
            "session_id": "a33b74dedc",
            "agent": "listing",
            "kind": "tool_call",
            "title": "generate_listing",
            "detail": {
              "tool": "generate_listing",
              "market": "US",
              "provider": "mock"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 9,
            "ts": "2026-12-07T21:16:17.338",
            "session_id": "a33b74dedc",
            "agent": "listing",
            "kind": "tool_call",
            "title": "validate_schema",
            "detail": {
              "tool": "validate_schema",
              "errors": [],
              "passed": true
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 10,
            "ts": "2026-12-07T21:16:17.338",
            "session_id": "a33b74dedc",
            "agent": "listing",
            "kind": "agent_end",
            "title": "Listing 草稿已生成",
            "detail": {
              "lang": "en-US",
              "bullets": 5
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 11,
            "ts": "2026-12-07T21:16:17.338",
            "session_id": "a33b74dedc",
            "agent": "compliance",
            "kind": "agent_start",
            "title": "合规审查官 接手",
            "detail": {
              "agent": "compliance",
              "tools": [
                "check_banned_terms",
                "rag_lookup",
                "check_grounded_numbers"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 12,
            "ts": "2026-12-07T21:16:17.338",
            "session_id": "a33b74dedc",
            "agent": "compliance",
            "kind": "tool_call",
            "title": "check_banned_terms",
            "detail": {
              "tool": "check_banned_terms",
              "text": "Stainless steel vacuum tumbler with matte finish, 500ml capacity",
              "engine": "deterministic-code"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 13,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "compliance",
            "kind": "tool_call",
            "title": "rag_lookup",
            "detail": {
              "tool": "rag_lookup",
              "query": "绝对化用语 禁用词 US 政策 条款",
              "hits": [
                "P-ADS-001",
                "P-ADS-006",
                "P-ADS-008"
              ],
              "abstained": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 14,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "compliance",
            "kind": "gate",
            "title": "闸门判定",
            "detail": {
              "violations": 0,
              "ungrounded_numbers": 0,
              "decision": "PASS"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 15,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "pricing",
            "kind": "agent_start",
            "title": "定价策略师 接手",
            "detail": {
              "agent": "pricing",
              "tools": [
                "suggest_price",
                "fx_rate",
                "hs_lookup"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 16,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "pricing",
            "kind": "tool_call",
            "title": "suggest_price",
            "detail": {
              "tool": "suggest_price",
              "cost_cny": 38.0,
              "market": "US"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 17,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "pricing",
            "kind": "agent_end",
            "title": "定价建议已生成",
            "detail": {
              "suggested": 17.77,
              "currency": "USD"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 18,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "service",
            "kind": "agent_start",
            "title": "客服主管 接手",
            "detail": {
              "agent": "service",
              "tools": [
                "faq_generate",
                "kb_write"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 19,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "service",
            "kind": "tool_call",
            "title": "faq_generate",
            "detail": {
              "tool": "faq_generate",
              "provider": "mock"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 20,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "service",
            "kind": "approval_required",
            "title": "写操作等待人工批准",
            "detail": {
              "tool": "kb_write",
              "effect": "写入客服知识库",
              "count": 2,
              "task_id": "64e0e7ef92"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 21,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "service",
            "kind": "agent_end",
            "title": "FAQ 草稿已生成（未写库）",
            "detail": {
              "count": 2
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 22,
            "ts": "2026-12-07T21:16:17.339",
            "session_id": "a33b74dedc",
            "agent": "orchestrator",
            "kind": "result",
            "title": "任务完成",
            "detail": {
              "agents": 5,
              "elapsed_ms": 4.196,
              "blocked_at": null
            },
            "latency_ms": 4.196,
            "cost_cny": 0.0
          }
        ],
        "elapsed_ms": 4.196,
        "cost_cny": 0.0,
        "blocked_at": null,
        "pending_approval": {
          "task_id": "64e0e7ef92",
          "effect": "写入客服知识库",
          "count": 2
        },
        "degraded": false
      }
    },
    {
      "key": "审查",
      "message": "审查文案：This is the best tumbler",
      "result": {
        "session_id": "f265a0e4d2",
        "agent": {
          "id": "compliance",
          "name": "合规审查官",
          "code": "COMPLIANCE",
          "badge": "C",
          "description": "代码级闸门：禁用词、编造参数、政策引用；不把判定交给模型",
          "tools": [
            "check_banned_terms",
            "rag_lookup",
            "check_grounded_numbers"
          ],
          "prompts": [
            "审查文案：This is the best tumbler",
            "查一下 FDA approved 能不能写"
          ],
          "accent": "teal"
        },
        "agents_involved": [
          {
            "id": "compliance",
            "name": "合规审查官",
            "code": "COMPLIANCE",
            "badge": "C",
            "description": "代码级闸门：禁用词、编造参数、政策引用；不把判定交给模型",
            "tools": [
              "check_banned_terms",
              "rag_lookup",
              "check_grounded_numbers"
            ],
            "prompts": [
              "审查文案：This is the best tumbler",
              "查一下 FDA approved 能不能写"
            ],
            "accent": "teal"
          }
        ],
        "route_reason": "意图匹配「合规|违规|禁售|审查|禁用词|能不能写|检查|审核|拒答|广告法」，路由到 合规审查官",
        "orchestrated": false,
        "plan": [
          "compliance"
        ],
        "reply": "[合规审查官] 合规闸门拦截：发现 1 处违规词、0 处编造参数，下游上架动作已终止。 判定由代码执行，不由模型自评。",
        "cards": [
          {
            "type": "kv",
            "title": "审查结果 · BLOCKED",
            "items": [
              {
                "k": "ADS-001",
                "v": "命中「best」· 依据 P-ADS-001"
              }
            ]
          },
          {
            "type": "list",
            "title": "引用政策条款",
            "items": [
              "P-ADS-001",
              "P-US-002",
              "P-PLAT-003"
            ]
          }
        ],
        "evidence": [
          {
            "doc_id": "P-ADS-001",
            "quote": "商品标题与描述不得使用 best、最好的、最顶级等绝对化最高级表述。Deck: absolute superlatives such as best are prohibited in listings.",
            "score": 0.032787,
            "channel": "hybrid"
          },
          {
            "doc_id": "P-US-002",
            "quote": "美国站禁止使用 fda certified 这一不存在的认证名称，正确表述为 FDA registered（如适用）。",
            "score": 0.031498,
            "channel": "hybrid"
          },
          {
            "doc_id": "P-PLAT-003",
            "quote": "美国站颜色与尺寸变体应合并到同一父 ASIN，不得拆成独立 listing 重复铺货。",
            "score": 0.031498,
            "channel": "hybrid"
          }
        ],
        "events": [
          {
            "seq": 1,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "orchestrator",
            "kind": "route",
            "title": "意图路由",
            "detail": {
              "message": "审查文案：This is the best tumbler",
              "reason": "意图匹配「合规|违规|禁售|审查|禁用词|能不能写|检查|审核|拒答|广告法」，路由到 合规审查官",
              "plan": [
                "compliance"
              ],
              "orchestrated": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 2,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "compliance",
            "kind": "agent_start",
            "title": "合规审查官 接手",
            "detail": {
              "agent": "compliance",
              "tools": [
                "check_banned_terms",
                "rag_lookup",
                "check_grounded_numbers"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 3,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "compliance",
            "kind": "tool_call",
            "title": "check_banned_terms",
            "detail": {
              "tool": "check_banned_terms",
              "text": "This is the best tumbler",
              "engine": "deterministic-code"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 4,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "compliance",
            "kind": "tool_call",
            "title": "rag_lookup",
            "detail": {
              "tool": "rag_lookup",
              "query": "best US 政策 条款",
              "hits": [
                "P-ADS-001",
                "P-US-002",
                "P-PLAT-003"
              ],
              "abstained": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 5,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "compliance",
            "kind": "gate",
            "title": "闸门判定",
            "detail": {
              "violations": 1,
              "ungrounded_numbers": 0,
              "decision": "BLOCKED"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 6,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "orchestrator",
            "kind": "halt",
            "title": "流程因闸门阻断而终止",
            "detail": {
              "at": "compliance",
              "remaining": []
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 7,
            "ts": "2026-12-07T21:16:17.340",
            "session_id": "f265a0e4d2",
            "agent": "orchestrator",
            "kind": "result",
            "title": "任务完成",
            "detail": {
              "agents": 1,
              "elapsed_ms": 0.957,
              "blocked_at": "compliance"
            },
            "latency_ms": 0.957,
            "cost_cny": 0.0
          }
        ],
        "elapsed_ms": 0.957,
        "cost_cny": 0.0,
        "blocked_at": "compliance",
        "pending_approval": null,
        "degraded": false
      }
    },
    {
      "key": "建议价",
      "message": "给这款杯子算美国站建议价",
      "result": {
        "session_id": "496bfb3064",
        "agent": {
          "id": "pricing",
          "name": "定价策略师",
          "code": "PRICING",
          "badge": "P",
          "description": "按成本、运费、佣金与竞品带计算建议售价",
          "tools": [
            "suggest_price",
            "fx_rate",
            "hs_lookup"
          ],
          "prompts": [
            "给这款杯子算美国站建议价",
            "成本 38 元该怎么定价"
          ],
          "accent": "amber"
        },
        "agents_involved": [
          {
            "id": "pricing",
            "name": "定价策略师",
            "code": "PRICING",
            "badge": "P",
            "description": "按成本、运费、佣金与竞品带计算建议售价",
            "tools": [
              "suggest_price",
              "fx_rate",
              "hs_lookup"
            ],
            "prompts": [
              "给这款杯子算美国站建议价",
              "成本 38 元该怎么定价"
            ],
            "accent": "amber"
          }
        ],
        "route_reason": "意图匹配「定价|价格|售价|建议价|报价|汇率|成本|毛利」，路由到 定价策略师",
        "orchestrated": false,
        "plan": [
          "pricing"
        ],
        "reply": "[定价策略师] 建议售价 17.77 USD：成本底线 15.45，竞品均价 24.47，取两者约束后的较小值。",
        "cards": [
          {
            "type": "kv",
            "title": "定价明细",
            "items": [
              {
                "k": "商品成本",
                "v": "Y38.0"
              },
              {
                "k": "头程运费",
                "v": "Y18.0"
              },
              {
                "k": "平台佣金",
                "v": "15%"
              },
              {
                "k": "成本底线价",
                "v": "15.45 USD"
              },
              {
                "k": "竞品均价",
                "v": "24.47 USD"
              },
              {
                "k": "建议售价",
                "v": "17.77 USD"
              },
              {
                "k": "HS 编码",
                "v": "9617.00"
              }
            ]
          }
        ],
        "evidence": [],
        "events": [
          {
            "seq": 1,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "496bfb3064",
            "agent": "orchestrator",
            "kind": "route",
            "title": "意图路由",
            "detail": {
              "message": "给这款杯子算美国站建议价",
              "reason": "意图匹配「定价|价格|售价|建议价|报价|汇率|成本|毛利」，路由到 定价策略师",
              "plan": [
                "pricing"
              ],
              "orchestrated": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 2,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "496bfb3064",
            "agent": "pricing",
            "kind": "agent_start",
            "title": "定价策略师 接手",
            "detail": {
              "agent": "pricing",
              "tools": [
                "suggest_price",
                "fx_rate",
                "hs_lookup"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 3,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "496bfb3064",
            "agent": "pricing",
            "kind": "tool_call",
            "title": "suggest_price",
            "detail": {
              "tool": "suggest_price",
              "cost_cny": 38.0,
              "market": "US"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 4,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "496bfb3064",
            "agent": "pricing",
            "kind": "agent_end",
            "title": "定价建议已生成",
            "detail": {
              "suggested": 17.77,
              "currency": "USD"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 5,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "496bfb3064",
            "agent": "orchestrator",
            "kind": "result",
            "title": "任务完成",
            "detail": {
              "agents": 1,
              "elapsed_ms": 0.461,
              "blocked_at": null
            },
            "latency_ms": 0.461,
            "cost_cny": 0.0
          }
        ],
        "elapsed_ms": 0.461,
        "cost_cny": 0.0,
        "blocked_at": null,
        "pending_approval": null,
        "degraded": false
      }
    },
    {
      "key": "评论",
      "message": "分析这款保温杯的评论卖点",
      "result": {
        "session_id": "eea8cab3f5",
        "agent": {
          "id": "sourcing",
          "name": "选品分析师",
          "code": "SOURCING",
          "badge": "S",
          "description": "从评论与竞品数据中挖掘卖点、痛点与差异化机会",
          "tools": [
            "review_mining",
            "competitor_scan"
          ],
          "prompts": [
            "分析这款保温杯的评论卖点",
            "竞品之间有什么差异化机会"
          ],
          "accent": "blue"
        },
        "agents_involved": [
          {
            "id": "sourcing",
            "name": "选品分析师",
            "code": "SOURCING",
            "badge": "S",
            "description": "从评论与竞品数据中挖掘卖点、痛点与差异化机会",
            "tools": [
              "review_mining",
              "competitor_scan"
            ],
            "prompts": [
              "分析这款保温杯的评论卖点",
              "竞品之间有什么差异化机会"
            ],
            "accent": "blue"
          }
        ],
        "route_reason": "意图匹配「评论|选品|卖点|竞品|差异化|洞察」，路由到 选品分析师",
        "orchestrated": false,
        "plan": [
          "sourcing"
        ],
        "reply": "[选品分析师] 从 5 条评论中提炼出 5 个高频卖点，竞品均价 24.47 USD。差异化机会集中在颜色规格与容量选择。",
        "cards": [
          {
            "type": "list",
            "title": "高频卖点",
            "items": [
              "keeps",
              "coffee",
              "hours",
              "matte",
              "finish"
            ]
          },
          {
            "type": "kv",
            "title": "选品概览",
            "items": [
              {
                "k": "评论样本",
                "v": 5
              },
              {
                "k": "竞品数",
                "v": 3
              },
              {
                "k": "目标人群",
                "v": "通勤与户外饮用人群"
              }
            ]
          }
        ],
        "evidence": [],
        "events": [
          {
            "seq": 1,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "eea8cab3f5",
            "agent": "orchestrator",
            "kind": "route",
            "title": "意图路由",
            "detail": {
              "message": "分析这款保温杯的评论卖点",
              "reason": "意图匹配「评论|选品|卖点|竞品|差异化|洞察」，路由到 选品分析师",
              "plan": [
                "sourcing"
              ],
              "orchestrated": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 2,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "eea8cab3f5",
            "agent": "sourcing",
            "kind": "agent_start",
            "title": "选品分析师 接手",
            "detail": {
              "agent": "sourcing",
              "tools": [
                "review_mining",
                "competitor_scan"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 3,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "eea8cab3f5",
            "agent": "sourcing",
            "kind": "tool_call",
            "title": "review_mining",
            "detail": {
              "tool": "review_mining",
              "reviews": 5,
              "top_terms": [
                "keeps",
                "coffee",
                "hours",
                "matte",
                "finish"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 4,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "eea8cab3f5",
            "agent": "sourcing",
            "kind": "tool_call",
            "title": "competitor_scan",
            "detail": {
              "tool": "competitor_scan",
              "count": 3,
              "avg_price": 24.47
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 5,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "eea8cab3f5",
            "agent": "sourcing",
            "kind": "agent_end",
            "title": "选品结论已生成",
            "detail": {
              "selling_points": [
                "keeps",
                "coffee",
                "hours",
                "matte",
                "finish"
              ],
              "latency_ms": 0.106
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 6,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "eea8cab3f5",
            "agent": "orchestrator",
            "kind": "result",
            "title": "任务完成",
            "detail": {
              "agents": 1,
              "elapsed_ms": 0.136,
              "blocked_at": null
            },
            "latency_ms": 0.136,
            "cost_cny": 0.0
          }
        ],
        "elapsed_ms": 0.136,
        "cost_cny": 0.0,
        "blocked_at": null,
        "pending_approval": null,
        "degraded": false
      }
    },
    {
      "key": "FAQ",
      "message": "生成退换货 FAQ",
      "result": {
        "session_id": "e454ef2f75",
        "agent": {
          "id": "service",
          "name": "客服主管",
          "code": "SERVICE",
          "badge": "V",
          "description": "生成多语言 FAQ 知识条目；写库需人工批准",
          "tools": [
            "faq_generate",
            "kb_write"
          ],
          "prompts": [
            "生成退换货 FAQ",
            "准备客服知识条目"
          ],
          "accent": "coral"
        },
        "agents_involved": [
          {
            "id": "service",
            "name": "客服主管",
            "code": "SERVICE",
            "badge": "V",
            "description": "生成多语言 FAQ 知识条目；写库需人工批准",
            "tools": [
              "faq_generate",
              "kb_write"
            ],
            "prompts": [
              "生成退换货 FAQ",
              "准备客服知识条目"
            ],
            "accent": "coral"
          }
        ],
        "route_reason": "意图匹配「客服|退货|退款|faq|问答|知识条目」，路由到 客服主管",
        "orchestrated": false,
        "plan": [
          "service"
        ],
        "reply": "[客服主管] 已生成 2 条客服 FAQ 草稿。写入知识库属于有副作用的操作，需要人工批准——点右侧「批准写入」后才会真正落库。",
        "cards": [
          {
            "type": "list",
            "title": "FAQ 草稿",
            "items": [
              "是否支持退换货 -> 依据 P-CS-001，签收后 30 天内可申请。",
              "材质与容量 -> 依据 P-CAT-001，需展示容量与材质属性。"
            ]
          }
        ],
        "evidence": [],
        "events": [
          {
            "seq": 1,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "e454ef2f75",
            "agent": "orchestrator",
            "kind": "route",
            "title": "意图路由",
            "detail": {
              "message": "生成退换货 FAQ",
              "reason": "意图匹配「客服|退货|退款|faq|问答|知识条目」，路由到 客服主管",
              "plan": [
                "service"
              ],
              "orchestrated": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 2,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "e454ef2f75",
            "agent": "service",
            "kind": "agent_start",
            "title": "客服主管 接手",
            "detail": {
              "agent": "service",
              "tools": [
                "faq_generate",
                "kb_write"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 3,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "e454ef2f75",
            "agent": "service",
            "kind": "tool_call",
            "title": "faq_generate",
            "detail": {
              "tool": "faq_generate",
              "provider": "mock"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 4,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "e454ef2f75",
            "agent": "service",
            "kind": "approval_required",
            "title": "写操作等待人工批准",
            "detail": {
              "tool": "kb_write",
              "effect": "写入客服知识库",
              "count": 2,
              "task_id": "6081976191"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 5,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "e454ef2f75",
            "agent": "service",
            "kind": "agent_end",
            "title": "FAQ 草稿已生成（未写库）",
            "detail": {
              "count": 2
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 6,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "e454ef2f75",
            "agent": "orchestrator",
            "kind": "result",
            "title": "任务完成",
            "detail": {
              "agents": 1,
              "elapsed_ms": 0.129,
              "blocked_at": null
            },
            "latency_ms": 0.129,
            "cost_cny": 0.0
          }
        ],
        "elapsed_ms": 0.129,
        "cost_cny": 0.0,
        "blocked_at": null,
        "pending_approval": {
          "task_id": "6081976191",
          "effect": "写入客服知识库",
          "count": 2
        },
        "degraded": false
      }
    },
    {
      "key": "Listing",
      "message": "生成美国站英文 Listing",
      "result": {
        "session_id": "8ead3da85a",
        "agent": {
          "id": "listing",
          "name": "Listing 文案官",
          "code": "LISTING",
          "badge": "L",
          "description": "生成多语言标题、卖点与关键词，输出前做结构校验",
          "tools": [
            "generate_listing",
            "localize",
            "validate_schema"
          ],
          "prompts": [
            "生成美国站英文 Listing",
            "把标题本地化成日语"
          ],
          "accent": "purple"
        },
        "agents_involved": [
          {
            "id": "listing",
            "name": "Listing 文案官",
            "code": "LISTING",
            "badge": "L",
            "description": "生成多语言标题、卖点与关键词，输出前做结构校验",
            "tools": [
              "generate_listing",
              "localize",
              "validate_schema"
            ],
            "prompts": [
              "生成美国站英文 Listing",
              "把标题本地化成日语"
            ],
            "accent": "purple"
          }
        ],
        "route_reason": "意图匹配「文案|标题|描述|listing|翻译|多语言|本地化」，路由到 Listing 文案官",
        "orchestrated": false,
        "plan": [
          "listing"
        ],
        "reply": "[Listing 文案官] 已生成 en-US 版本 Listing 草稿，结构校验通过。参数全部取自商品原始资料，未做数值推断。",
        "cards": [
          {
            "type": "kv",
            "title": "标题",
            "items": [
              {
                "k": "en-US",
                "v": "Stainless Steel Vacuum Insulated Tumbler | 不锈钢真空保温杯 500ml 哑光黑"
              }
            ]
          },
          {
            "type": "list",
            "title": "卖点 bullets",
            "items": [
              "500ml 容量",
              "304 不锈钢内胆",
              "真空断热结构",
              "哑光黑防指纹涂层",
              "可拆洗杯盖"
            ]
          },
          {
            "type": "chips",
            "title": "后台关键词",
            "items": [
              "vacuum insulated",
              "stainless steel",
              "commute",
              "leak resistant"
            ]
          }
        ],
        "evidence": [],
        "events": [
          {
            "seq": 1,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "8ead3da85a",
            "agent": "orchestrator",
            "kind": "route",
            "title": "意图路由",
            "detail": {
              "message": "生成美国站英文 Listing",
              "reason": "意图匹配「文案|标题|描述|listing|翻译|多语言|本地化」，路由到 Listing 文案官",
              "plan": [
                "listing"
              ],
              "orchestrated": false
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 2,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "8ead3da85a",
            "agent": "listing",
            "kind": "agent_start",
            "title": "Listing 文案官 接手",
            "detail": {
              "agent": "listing",
              "tools": [
                "generate_listing",
                "localize",
                "validate_schema"
              ]
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 3,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "8ead3da85a",
            "agent": "listing",
            "kind": "tool_call",
            "title": "generate_listing",
            "detail": {
              "tool": "generate_listing",
              "market": "US",
              "provider": "mock"
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 4,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "8ead3da85a",
            "agent": "listing",
            "kind": "tool_call",
            "title": "validate_schema",
            "detail": {
              "tool": "validate_schema",
              "errors": [],
              "passed": true
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 5,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "8ead3da85a",
            "agent": "listing",
            "kind": "agent_end",
            "title": "Listing 草稿已生成",
            "detail": {
              "lang": "en-US",
              "bullets": 5
            },
            "latency_ms": 0.0,
            "cost_cny": 0.0
          },
          {
            "seq": 6,
            "ts": "2026-12-07T21:16:17.341",
            "session_id": "8ead3da85a",
            "agent": "orchestrator",
            "kind": "result",
            "title": "任务完成",
            "detail": {
              "agents": 1,
              "elapsed_ms": 0.081,
              "blocked_at": null
            },
            "latency_ms": 0.081,
            "cost_cny": 0.0
          }
        ],
        "elapsed_ms": 0.081,
        "cost_cny": 0.0,
        "blocked_at": null,
        "pending_approval": null,
        "degraded": false
      }
    }
  ],
  "knowledge": [
    {
      "query": "退换货 30 天 政策",
      "abstained": false,
      "answer": "依据以下政策条款生成：P-CS-001；P-CS-003",
      "results": [
        {
          "doc_id": "P-CS-001",
          "quote": "标准退换货窗口为签收后 30 天，定制类商品可约定不支持无理由退货但需在购买前明示。",
          "score": 0.032787,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-CS-003",
          "quote": "欧盟消费者享有 14 天撤回权，卖家需在订单确认页提供撤回权说明与表格模板。",
          "score": 0.016129,
          "channel": "hybrid"
        }
      ],
      "custom_entries": []
    },
    {
      "query": "FDA approved 认证",
      "abstained": false,
      "answer": "依据以下政策条款生成：P-ADS-005；P-US-002；P-EU-001",
      "results": [
        {
          "doc_id": "P-ADS-005",
          "quote": "未取得授权不得标注 FDA approved 或暗示官方认证。Do not state FDA approved without authorization.",
          "score": 0.032787,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-US-002",
          "quote": "美国站禁止使用 fda certified 这一不存在的认证名称，正确表述为 FDA registered（如适用）。",
          "score": 0.032258,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-EU-001",
          "quote": "欧盟站不得写 ce certified，CE 是自我声明符合性标志而非第三方认证，应写 CE marking。",
          "score": 0.030798,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-LOG-004",
          "quote": "日本站食品接触类商品需符合食品卫生法要求， provide 材质说明与检测文件。",
          "score": 0.015873,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-ADS-001",
          "quote": "商品标题与描述不得使用 best、最好的、最顶级等绝对化最高级表述。Deck: absolute superlatives such as best are prohibited in listings.",
          "score": 0.015625,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-ADS-003",
          "quote": "禁止使用 guaranteed、包赔、必见效等结果保证类措辞。Guaranteed outcome wording is not allowed.",
          "score": 0.015385,
          "channel": "hybrid"
        }
      ],
      "custom_entries": []
    },
    {
      "query": "HS 编码 报关",
      "abstained": false,
      "answer": "依据以下政策条款生成：P-TAX-001；P-TAX-004；P-LOG-003",
      "results": [
        {
          "doc_id": "P-TAX-001",
          "quote": "出口报关需按材质与用途确定 HS 编码，保温杯类常见归入 9617 或 7323，需以海关裁定为准。",
          "score": 0.032787,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-TAX-004",
          "quote": "申请出口退税需保留采购发票、报关单与收汇凭证，单证不一致会影响退税进度。",
          "score": 0.032258,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-LOG-003",
          "quote": "欧盟 150 欧元以下包裹可使用 IOSS 简化申报，需在面单标注 IOSS 编号。",
          "score": 0.015873,
          "channel": "hybrid"
        }
      ],
      "custom_entries": []
    },
    {
      "query": "锂电池 空运",
      "abstained": false,
      "answer": "依据以下政策条款生成：P-LOG-001；P-TAX-002",
      "results": [
        {
          "doc_id": "P-LOG-001",
          "quote": "含锂电池商品需按 UN38.3 提供测试报告，空运渠道通常限制电池容量并做好绝缘包装。",
          "score": 0.032787,
          "channel": "hybrid"
        },
        {
          "doc_id": "P-TAX-002",
          "quote": "欧盟包装法与电池法要求卖家完成 EPR 注册并在商品页展示注册号，未注册可能被下架。",
          "score": 0.032258,
          "channel": "hybrid"
        }
      ],
      "custom_entries": []
    }
  ],
  "recorded_by": "scripts/record_offline_demo.py",
  "note": "预录自 AgentPlatform 真实运行；离线模式下为回放，不调用后端"
};
