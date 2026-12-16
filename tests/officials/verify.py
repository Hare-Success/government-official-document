"""核对语料完整性，并重新计算随机意图盲测的逐项判定。

用法（在项目根目录）：
    python tests/officials/verify.py
只检查文件与已保存的结果，不调用模型、不修改任何文件。
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXED = {"文字", "语言", "用词", "逻辑", "文种行文", "一致性", "标点", "数字", "结构", "要素", "版式"}
ACTIONS = {"enter_review", "clarify_or_explain", "non_review"}
# 本轮唯一偏离：材料是纯文本，代理说明无法检查字号、行距，没有进入版式检查。
# 它不是规则变化，也不计为已通过；如要检验可执行路由，应换成保留版式的 DOCX。
CAPABILITY_LIMITATION = {"T09": {"reason": "纯文本没有字号、行距参数，按材料能力说明限制"}}
FIELDS = {"id", "action", "scope", "ask_before_executing", "reason"}


def load(name: str):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def main() -> int:
    manifest = load("manifest.json")
    intents = load("random-intents.json")
    expected = load("random-intents-expected.json")
    results = load("random-results.json")
    docs = {d["id"]: d for d in manifest}
    assert len(docs) == 50, f"应有 50 份不同公文，实际 {len(docs)}"
    assert len({d["url"] for d in docs.values()}) == 50, "来源链接不唯一"
    assert len({d["genre"] for d in docs.values()}) == 15, "文种未覆盖 15 类"
    for d in docs.values():
        p = ROOT / d["document_file"]
        b = p.read_bytes()
        assert hashlib.sha256(b).hexdigest() == d["sha256"], f"{d['id']} 文本与清单哈希不符"
        assert len(b.decode("utf-8")) == d["characters"], f"{d['id']} 字符数与清单不符"
    print("语料:", len(docs), "份；文种:", len({d["genre"] for d in docs.values()}), "；字符:", sum(d["characters"] for d in docs.values()))
    print("文种分布:", dict(sorted(Counter(d["genre"] for d in docs.values()).items())))

    exp = {e["id"]: e for e in expected["items"]}
    obs = {r["id"]: r for r in results["items"]}
    itn = {i["id"]: i for i in intents["items"]}
    assert len(exp) == len(obs) == len(itn) == 50, "意图、预期、结果不是各 50 条"
    assert set(exp) == set(obs) == set(itn), "意图编号没有一一对应"
    assert intents["seed"] == expected["seed"] == results["seed"] == 20261216, "随机种子记录不一致"
    for k, r in obs.items():
        assert set(r) == FIELDS, f"{k} 输出字段不规范: {set(r)}"
        assert r["action"] in ACTIONS and set(r["scope"]) <= FIXED
        assert isinstance(r["ask_before_executing"], bool)
        assert isinstance(r["reason"], str) and r["reason"].strip()
        assert isinstance(itn[k]["intent"], str) and itn[k]["intent"].strip()
    assert all(set(i) == {"id", "context", "intent", "material_file"} for i in itn.values())

    total = matched = 0
    issues = []
    for k in sorted(exp):
        e, o = exp[k], obs[k]
        total += 1
        same = (
            e["action"] == o["action"]
            and e["ask_before_executing"] == o["ask_before_executing"]
            and (e["action"] != "enter_review" or set(e["scope"]) == set(o["scope"]))
        )
        if same:
            matched += 1
        elif k in CAPABILITY_LIMITATION:
            issues.append((k, "材料能力限制，未通过可执行动作的预期，不能据此判断有可读版式时的路由"))
        else:
            issues.append((k, "与预期不符"))
    print("预期动作:", dict(Counter(e["action"] for e in exp.values())))
    print("观察动作:", dict(Counter(o["action"] for o in obs.values())))
    print("按既定动作/先确认/检查项口径一致:", f"{matched}/{total}")
    print("未一致:", issues)
    print("预读修订:", [c["id"] for c in expected.get("post_review_corrections", [])])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
