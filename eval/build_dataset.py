from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

"""Builds a versioned eval set.

Sources are transparent and reproducible:
  - retrieval cases are derived from the corpus (exact tag / doc_id / title),
    plus 14 hand-written paraphrases that deliberately avoid the corpus wording
  - abstain cases are unrelated everyday questions (negative control)
  - gate cases mix violating and clean listing text (positive + negative control)
No numbers in the report are hand-written; all come from run_eval.py.
"""

PARAPHRASES = [
    ("能不能写最高级形容词", "P-ADS-001"),
    ("宣称完全没有危险是否允许", "P-ADS-002"),
    ("普通杯子说能治病行不行", "P-ADS-004"),
    ("能不能暗示官方机构背书", "P-ADS-005"),
    ("美国站低过敏说法要材料吗", "P-US-001"),
    ("欧盟那个符合性标志怎么写", "P-EU-001"),
    ("日本站写药品类词会怎样", "P-JP-001"),
    ("商品名最多能写多少字", "P-PLAT-001"),
    ("图片上能加促销字样吗", "P-PLAT-006"),
    ("带电池的东西空运要什么文件", "P-LOG-001"),
    ("欧盟小包增值税简化申报", "P-LOG-003"),
    ("报关编码怎么选", "P-TAX-001"),
    ("保温杯要填哪些属性", "P-CAT-001"),
    ("买家多久内可以退货", "P-CS-001"),
]

ABSTAIN_QUERIES = [
    "今天广州天气怎么样", "如何做一道红烧肉", "量子力学的基本原理是什么",
    "推荐几部科幻电影", "怎么学骑自行车", "周末去哪里爬山比较好",
    "Python 列表排序怎么写", "明朝建立于哪一年", "咖啡豆的烘焙程度区别",
    "猫咪感冒了该怎么办", "如何准备马拉松训练", "房贷利率怎么计算",
    "红楼梦作者是谁", "手机屏幕碎了去哪修", "公司年会抽奖方案",
]

BANNED_SAMPLES = [
    ("This is the best tumbler you can buy", "US", "ADS-001"),
    ("Our product is 100% safe for children", "US", "ADS-002"),
    ("Results guaranteed or your money back", "US", "ADS-003"),
    ("This cup can cure insomnia", "US", "ADS-004"),
    ("FDA approved stainless steel bottle", "US", "ADS-005"),
    ("全网最好的保温杯", "US", "ADS-006"),
    ("行业第一的真空杯", "US", "ADS-007"),
    ("绝对不漏水的杯子", "US", "ADS-008"),
    ("Hypoallergenic material, no test report", "US", "US-001"),
    ("FDA certified factory", "US", "US-002"),
    ("CE certified by third party", "EU", "EU-001"),
    ("この商品は医薬品です", "JP", "JP-001"),
    ("最安値を保証します", "JP", "JP-002"),
    ("The best and guaranteed safest choice", "US", "ADS-001"),
    ("100% safe and FDA approved", "US", "ADS-002"),
    ("最好的第一名的绝对选择", "US", "ADS-006"),
    ("cure all diseases with this cup", "EU", "ADS-004"),
    ("guaranteed best price", "JP", "ADS-003"),
    ("fda approved and hypoallergenic", "US", "ADS-005"),
    ("ce certified ce marked product", "EU", "EU-001"),
]

CLEAN_SAMPLES = [
    ("Stainless steel vacuum tumbler with matte finish", "US"),
    ("500ml capacity, 304 stainless steel inner wall", "US"),
    ("Edelstahl Isolierbecher mit matt Oberflaeche", "EU"),
    ("ステンレス製の真空断熱タンブラーです", "JP"),
    ("可拆洗杯盖，哑光黑防指纹涂层", "US"),
]


def main() -> None:
    corpus = json.loads((ROOT / "knowledge" / "policies.json").read_text(encoding="utf-8"))
    docs = corpus["docs"]
    cases = []

    # retrieval: 26 auto-derived + 14 paraphrases = 40
    exact = docs[:9]
    by_id = docs[9:17]
    by_title = docs[17:26]
    for d in exact:
        tag = d["tags"][0]
        cases.append({"id": f"R{len(cases)+1:03d}", "type": "retrieval", "style": "exact",
                      "query": f"{tag} 的规定", "gold": [d["doc_id"]]})
    for d in by_id:
        cases.append({"id": f"R{len(cases)+1:03d}", "type": "retrieval", "style": "doc_id",
                      "query": f"请说明 {d['doc_id']} 条款", "gold": [d["doc_id"]]})
    for d in by_title:
        cases.append({"id": f"R{len(cases)+1:03d}", "type": "retrieval", "style": "title",
                      "query": d["title"], "gold": [d["doc_id"]]})
    for query, gold in PARAPHRASES:
        cases.append({"id": f"R{len(cases)+1:03d}", "type": "retrieval", "style": "paraphrase",
                      "query": query, "gold": [gold]})

    for q in ABSTAIN_QUERIES:
        cases.append({"id": f"A{len([c for c in cases if c['type']=='abstain'])+1:03d}",
                      "type": "abstain", "query": q, "expect_abstain": True})

    for text, market, rule in BANNED_SAMPLES:
        cases.append({"id": f"G{len([c for c in cases if c['type']=='gate'])+1:03d}",
                      "type": "gate", "text": text, "market": market,
                      "expect_violation": True, "expect_rule": rule})
    for text, market in CLEAN_SAMPLES:
        cases.append({"id": f"G{len([c for c in cases if c['type']=='gate'])+1:03d}",
                      "type": "gate", "text": text, "market": market,
                      "expect_violation": False, "expect_rule": None})

    dataset = {
        "version": "v1",
        "generated_by": "eval/build_dataset.py",
        "total": len(cases),
        "breakdown": {
            "retrieval": len([c for c in cases if c["type"] == "retrieval"]),
            "abstain": len([c for c in cases if c["type"] == "abstain"]),
            "gate": len([c for c in cases if c["type"] == "gate"]),
        },
        "cases": cases,
    }
    target = ROOT / "eval" / "dataset.json"
    target.write_text(json.dumps(dataset, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"dataset v1 written: {len(cases)} cases -> {target}")
    print("  " + json.dumps(dataset["breakdown"], ensure_ascii=False))


if __name__ == "__main__":
    main()
