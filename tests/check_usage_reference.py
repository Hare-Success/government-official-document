#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验用词/语言表达参考卡的独立性、简明结构和规则入口。

用法（在项目根目录）：python -B tests/check_usage_reference.py
只读，不调用模型，不修改文件，不依赖已移除的语料或统计底库。
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USAGE = ROOT / "references" / "usage"


def table_rows(path: Path, header_first: str, expected_columns: int) -> list[list[str]]:
    header: list[str] = []
    rows: list[list[str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not header:
            header = cells
            continue
        if all(set(c) <= {"-", ":"} for c in cells):
            continue
        if cells[0] == header_first:
            continue
        assert len(cells) == expected_columns, (path.name, cells)
        rows.append(cells)
    assert header and header[0] == header_first, (path.name, header)
    assert len(header) == expected_columns, (path.name, header)
    return rows


def main() -> int:
    # 1. 不再保留语料底库或中间数据，只留审查参考卡。
    for gone in ("distilled", "corpus", "raw"):
        assert not (ROOT / gone).exists(), f"{gone}/ 应已移除"
    assert {p.name for p in USAGE.iterdir()} == {"lexical-reference.md", "syntax-reference.md"}

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    content = (ROOT / "references" / "review-content.md").read_text(encoding="utf-8")
    workflow = (ROOT / "references" / "review-workflow.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)#]+)", readme):
        if not link.startswith(("http://", "https://")):
            assert (ROOT / link).exists(), f"README 链接失效: {link}"
    joined = "\n".join((skill, content, workflow, readme))
    for obsolete in ("distilled/", "corpus.jsonl", "vocabulary.json", "expressions.json",
                     "titles.json", "statistics.json", "distilled/build.py"):
        assert obsolete not in joined, f"规则或说明仍引用已删文件: {obsolete}"

    # 2. 用词卡：5 组、28 条；列只有 词语、用法提示、写法示例。
    lex_path = USAGE / "lexical-reference.md"
    lex = lex_path.read_text(encoding="utf-8")
    lex_rows = table_rows(lex_path, "词语", 3)
    assert len(lex_rows) == 28, len(lex_rows)
    lex_terms = [term for term, _, _ in lex_rows]
    assert len(set(lex_terms)) == 28
    assert lex.count("\n## ") == 7, "用词卡应有 5 个词语分组、使用边界和引用格式"
    for term, hint, example in lex_rows:
        assert term and hint and example, ("用词卡空字段", term)
        assert term in example, ("写法示例应使用该词语", term)
    for must in ("只在审查范围含“用词规范”", "不是规范", "卡内写法不能作为“明确错误”的依据",
                 "公文用词参考卡（仅作已见写法参照，非规范依据）"):
        assert must in lex, ("用词卡缺边界", must)

    # 3. 句式卡：7 组、27 条；列只有 适用范围、句式写法、写法示例。
    syn_path = USAGE / "syntax-reference.md"
    syn = syn_path.read_text(encoding="utf-8")
    syn_rows = table_rows(syn_path, "适用范围", 3)
    assert len(syn_rows) == 27, len(syn_rows)
    assert len({template for _, template, _ in syn_rows}) == 27
    assert syn.count("\n## ") == 9, "句式卡应有 7 个句式分组、使用边界和引用格式"
    for scope, template, example in syn_rows:
        assert scope and template and example, ("句式卡空字段", template)
        if "〔" in template or "〕" in template:
            assert "〔" in template and "〕" in template, ("模板槽位", template)
            assert example != template, ("应提供替换示例，而非照抄模板", template)
        else:
            assert example == template, ("固定写法示例应与模板一致", template)
    for must in ("只在审查范围含“语言表达”", "不是规范", "未见不判错",
                 "公文句式参考卡（仅作已见写法参照，非规范依据）"):
        assert must in syn, ("句式卡缺边界", must)

    # 4. 两张卡表格均为无编号的速查表，不留篇号、内部模式号及旧统计。
    for text in (lex, syn):
        rows = [line for line in text.splitlines() if line.startswith("| ") and not line.startswith("| ---")]
        joined_rows = "\n".join(rows)
        assert not re.search(r"\b(?:DOC\d+|B\d{4,}|B2X\d+)\b", joined_rows), "表格仍含来源编号"
        assert not re.search(r"(?<![A-Za-z0-9])(?:P\d{2}|R\d{2}|N\d{2}|G\d{2}|C\d{2})(?![A-Za-z0-9])", joined_rows), "表格仍含模式编号"
        for banned in ("命中篇", "机关数", "来源篇号", "doc_id", "doc_ids"):
            assert banned not in joined_rows, ("不应留旧统计字段", banned)

    # 5. 只接用词、语言表达；八列、三大类别与其它范围不变。
    assert "references/usage/lexical-reference.md" in skill
    assert "references/usage/syntax-reference.md" in skill
    lang = content.split("## 二、语言表达", 1)[1].split("## 三、用词规范", 1)[0]
    words = content.split("## 三、用词规范", 1)[1].split("## 四、内容逻辑", 1)[0]
    assert "syntax-reference.md" in lang and "lexical-reference.md" not in lang
    assert "lexical-reference.md" in words and "syntax-reference.md" not in words
    for section in (lang, words):
        assert "只用于优化建议或防误判" in section
        assert "明确错误" in section
    assert "参考卡边界" in workflow
    assert "每轮参考卡型优化建议合计不超过 3 条" in workflow
    assert "不得把参考卡作为明确错误的依据" in workflow
    assert "不得因卡内未见就判错" in workflow
    assert "语料参考：公文用词参考卡（仅作已见写法参照，非规范依据）。" in workflow
    assert "语料参考：公文句式参考卡（仅作已见写法参照，非规范依据）。" in workflow
    assert "不附篇数、机关数或来源编号" in workflow
    routing = (ROOT / "references" / "intent-routing.md").read_text(encoding="utf-8")
    assert "usage/lexical-reference" not in routing and "usage/syntax-reference" not in routing
    assert "- 列固定为“序号、位置、类型、判定、阻断、原文、修改建议、理由/依据”，顺序和名称不得增删改。" in workflow
    assert "### （三）阻断性问题" in workflow

    print(f"PASS standalone lexical_card={len(lex_rows)} syntax_card={len(syn_rows)} no legacy IDs/counts/assets")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
