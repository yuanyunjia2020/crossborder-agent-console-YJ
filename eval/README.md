# 评测说明

## 复现命令

```bash
python eval/build_dataset.py          # 生成 80 条版本化数据集
python eval/run_eval.py               # 产出 reports/metrics.json 与 EVAL_REPORT.md
python eval/run_eval.py --assert-min 0.90   # CI 模式：混合检索 Recall@5 低于阈值则退出码 1
python -m unittest discover -s tests -v     # 28 条单元测试
```

全部使用 Python 标准库，无需安装依赖、无需 API 密钥。

## 数据集构成（`eval/dataset.json` v1）

| 类型 | 条数 | 说明 |
|---|---|---|
| retrieval | 40 | 带 `gold` doc_id；含 exact(9)、doc_id(8)、title(9)、人工同义改写(14) |
| abstain | 15 | 与电商无关的日常生活问题，期望拒答（负面控制） |
| gate | 25 | 20 条含违规词文案 + 5 条正常文案（正面 + 对照组） |

生成逻辑透明写在 `eval/build_dataset.py`。14 条同义改写是手写的，刻意避开语料原词，
用于检验检索能否处理表述差异。

## 指标定义

- **Recall@5**：gold doc_id 出现在前 5 条结果中的查询占比。
- **MRR**：gold 首次出现名次倒数的均值；未命中记 0。
- **拒答正确率**：无关查询被 `answer()` 判为 `abstained` 的比例；同时报告「相关查询未拒答」作为对照组，防止服务整体失效造成的假绿。
- **违规词召回率**：违规样本中被对应规则命中的比例；同时报告正常文案误拦数。
- **引用可溯源率**：evidence 的 `quote` 必须能在 `policies.json` 原文中找到，且 `doc_id` 存在。
- **结构化字段合法率**：listing 输出通过 `validate_listing_schema()` 的运行占比。
- **成本**：Mock 模式为 0；真实模型按配置单价与 token 估算，报告中明确标注为估算值。

## 加新 case

在 `build_dataset.py` 的对应列表里追加，重新运行生成与评测脚本即可。
不要手改 `reports/` 下的文件——它们由脚本覆盖写入。

## 已知问题

- 评测集由同一份语料脚本生成，存在数据泄漏风险。
- 字符 n-gram 余弦是 embedding 的轻量替身，用于演示可测量的检索差异，不是语义向量。
- 拒答阈值 `MIN_COSINE = 0.055` 由本数据集校准；目前仍有 1 条无关查询（A007 `Python 列表排序怎么写`）误判为非拒答，已如实写入报告的失败样本。
