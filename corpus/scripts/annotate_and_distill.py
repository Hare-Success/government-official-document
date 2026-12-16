#!/usr/bin/env python3
"""Analyse every corpus document and build evidence-linked style references.

The labels are *observations from public documents*, not rules about correctness.
Sentence/function tags are a transparent first-pass heuristic; keep the source
text next to each tagged sentence so a reviewer can check any label.
"""
from __future__ import annotations

import collections
import csv
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis"
ANN = ROOT / "annotations"
PAT = OUT / "patterns.json"
DOCS = ROOT / "docs"

ROLE_PATTERNS = {
    "依据": r"(?:^|[，。\n；])\s*(?:根据|依据|按照|遵照|依照|参照)[^。；\n]{2,110}",
    "目的": r"(?:^|\n|[。；])\s*为(?:了)?[^。；\n]{1,100}(?:，|。|；|\n)",
    "引出主题": r"(?:现将|现就|现将有关|现提出|现批复|现函复|现答复|现通告|现公告|现印发|现予)[^。\n]{0,80}(?:如下[：:]|印发|转发|公布|发布|通知|通告|公告)",
    "义务要求": r"应当|必须|不得|禁止|严禁|一律|未经[^。，]{0,20}不得|须[^。，]{0,10}(?:提交|提供|执行|遵守|报)",
    "执行请求": r"(?:请|要|要求|责成|需|务必)[^。；\n]{0,70}(?:贯彻|执行|落实|遵照|实施|申报|组织|提供|复核|研究|开展|完成|报送|参加|负责|办理|学习|审议|批示|批准|同意)",
    "措施做法": r"加强|推进|推动|完善|健全|建立|开展|优化|提升|提高|强化|深化|规范|加快|促进|支持|鼓励|保障|统筹|狠抓|压实",
    "会议议定": r"会议(?:认为|指出|强调|要求|号召|听取|审议|研究|决定|同意|充分肯定|高度评价|还研究了)",
    "决定同意": r"决定|同意|批准|原则同意|审议通过|予以公布|予以印发|同意印发",
    "结语套语": r"^特此(?:通知|通告|公告|报告|批复|函复|函告|致函|函达|说明)[。！]?$|^妥否[，,]?请(?:批示|批准)[。？]?$|^以上(?:请示|报告|议案)[，,]?请(?:批示|审议|批准)[。]?$|^请予(?:批准|审议)[。]?$|^专此(?:函复|报告)[。]?$",
    "附件说明": r"附件\d?\s*[：:]|详见附件|见附件|附表|附件[，。]|^附件\d*$|^附[：:]|（详见附件",
    "联系方式": r"联系人|联系电话|联系方式|咨询电话|传真号码|电子邮箱|咨询热线|联系电话：",
    "公开发布": r"此件(?:公开发布|主动公开|依申请公开|社会公开)|公开形式|公开发布",
    "日期落款": r"^(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日$",
    "发文文号": r"^[\u4e00-\u9fa5A-Za-z]{1,14}(?:发|发字|办发|函|字)*\s*〔\s*20\d{2}\s*〕\s*\d+\s*号$",
}
ROLE_RX = {k: re.compile(v) for k, v in ROLE_PATTERNS.items()}

FREQUENT_WORDS = [
    "贯彻落实", "结合实际", "认真贯彻", "贯彻执行", "遵照执行", "统筹", "进一步",
    "持续", "加强", "切实", "严格", "规范", "有序", "依法", "依规", "落实",
    "推动", "提升", "优化", "强化", "保障", "支持", "鼓励", "引导", "确保",
    "坚持", "围绕", "深化", "完善", "健全", "开展", "加快", "促进", "压实", "狠抓",
]

FORMULAS = {
    "通知印发模板": ("通知", r"现将《[^》\n]{1,100}》[^。\n]{0,50}(?:印发|转发|下发|公布|发布)[^。\n]{0,35}"),
    "现就事项通知如下": ("通知", r"现就[^。\n]{0,80}?通知如下[：:]"),
    "现将事项通知如下": ("通知", r"现将[^。\n]{0,80}?通知如下[：:]"),
    "通知执行要求": ("通知", r"请(?:结合实际|认真|遵照|结合)[^。，\n]{0,30}(?:贯彻执行|贯彻落实|抓好落实|遵照执行|认真执行|执行|落实)"),
    "特此通知": ("通知", r"^特此通知[。]?$"),
    "通知缘由目的开头": ("通知", r"^为[^。\n]{2,95}"),
    "通知依据开头": ("通知", r"^(?:根据|依据|按照)[^。\n]{2,110}"),
    "通知经审定印发": ("通知", r"经[^。，\n]{1,24}(?:同意|审定|审议通过)[，,]?现(?:将|予)[^。\n]{0,90}(?:印发|转发|公布)[^。\n]{0,40}"),
    "通告引出事项": ("通告", r"现(?:就[^。\n]{0,70})?通告如下[：:]"),
    "特此通告": ("通告", r"特此通告[。]?"),
    "公告引出事项": ("公告", r"现(?:将|就)[^。\n]{0,70}公告如下[：:]"),
    "特此公告": ("公告", r"特此公告[。]?"),
    "批复收文语": ("批复", r"[^。\n]{0,40}(?:请示|报告)[^。\n]{0,15}收悉[。]?"),
    "批复答复语": ("批复", r"现批复如下[：:]"),
    "批复同意语": ("批复", r"(?:原则同意|同意|批准)[^。\n]{0,65}"),
    "函的结语": ("函", r"特此(?:函复|函告|致函|函达)[。]?|(?:现)?函复如下[：:]"),
    "请示请求语": ("请示", r"(?:妥否|当否)[，,]?请(?:批示|批准|批复|指示)[。？]?|以上请示[，,]?请(?:批示|批准)[。]?|请(?:予|予以)?批准[。]?"),
    "报告情况引出语": ("报告", r"现将[^。\n]{0,80}报告如下[：:]"),
    "报告结语": ("报告", r"特此报告[。]?|以上报告[，,]?请审阅[。]?"),
    "意见的总体要求": ("意见", r"(?:总体要求|总体目标|工作目标|主要目标|基本原则|总体思路)"),
    "意见的措施标题": ("意见", r"(?:^|\n)[一二三四五六七八九十]+、[^\n]{2,28}(?:措施|行动|保障|要求|任务|政策|机制|体系|重点)"),
    "通报情况语": ("通报", r"通报如下[：:]|现将[^。\n]{0,70}通报如下[：:]|予以通报表(?:扬|彰)|现予通报"),
    "通报事实引语": ("通报", r"经查|经核实|经研究|依据[^。\n]{0,80}规定|根据[^。\n]{0,80}(?:规定|办法|要求)"),
    "议案提请语": ("议案", r"提请[^。\n]{0,70}审议|请(?:予|予以)?审议|以上议案[，,]?请(?:予|予以)?审议"),
    "议案说明语": ("议案", r"现(?:将|就)[^。\n]{0,60}(?:说明|报告)如下[：:]|作如下说明[：:]"),
    "决定类别与事项": ("决定", r"^(?:决定|作出如下决定|决定如下)[：:]|^(?:经研究|经.{0,20}(?:同意|审议通过))[，,]?决定[^。\n]{0,90}|^[一二三四五六七八九十]+、[^。\n]{0,50}(?:授予|批准|同意|修改|废止)"),
    "决议审议语": ("决议", r"会议(?:认为|指出|强调|同意|决定|批准|审议|听取|号召)|批准[^。\n]{0,50}|一致同意"),
    "命令令文语": ("命令（令）", r"《[^》\n]{2,80}》已经[^。\n]{0,60}会议通过[，,]?现予公布|现予公布|现予发布"),
    "命令施行语": ("命令（令）", r"自[^。\n]{0,22}起施行"),
    "公报会议举行": ("公报", r"^[^。\n]{4,45}(?:全体会议)[，,]?于[^。\n]{1,36}(?:举行|召开)"),
    "公报全体会议": ("公报", r"全会(?:听取|审议|通过|指出|强调|提出|决定|号召|认为|充分肯定|高度评价|增选|决定递补)"),
    "纪要会议引出": ("纪要", r"会议(?:传达学习|传达|听取|指出|强调|要求|认为|审议|研究|还研究)"),
    "纪要现纪要如下": ("纪要", r"现纪要如下[：:]?"),
    "纪要出席列席": ("纪要", r"出席(?:会议)?(?:的有|者)|应邀出席|列席(?:会议)?|请假|分送[：:]"),
}

def strip_title_period(s: str) -> str:
    return s.strip()


def split_sentences(text: str) -> list[str]:
    """Split Chinese prose into displayable sentences without rewriting characters."""
    ans = []
    for part in re.split(r"\n+", text):
        for s in re.split(r"(?<=[。！？!?])", part.strip()):
            s = s.strip()
            if s:
                ans.append(s)
    return ans


def detect_roles(s: str) -> list[str]:
    tags = []
    for k, rx in ROLE_RX.items():
        if rx.search(s):
            tags.append(k)
    if len(s) <= 105 and (s.endswith("：") or s.endswith(":")) and not any(x in s for x in ("如下", "以下", "报告如下", "通知如下", "批复如下")):
        tags.append("主送")
    if len(s) <= 95 and (s == "各位代表：" or s.startswith("各位代表")):
        tags.append("主送")
    return tags


def main():
    for p in (OUT, ANN, DOCS):
        p.mkdir(parents=True, exist_ok=True)
    rows = [json.loads(l) for l in (ROOT / "corpus_final.jsonl").open(encoding="utf-8") if l.strip()]
    assert len(rows) == 667
    docs, units_out = [], []
    formula_hits = collections.defaultdict(list)
    word_rows = []
    for doc in rows:
        body = doc["body"].strip()
        doc_id, typ = doc["doc_id"], doc["doc_type"]
        paragraphs = [x.strip() for x in body.splitlines() if x.strip()]
        units = []
        for pi, para in enumerate(paragraphs, 1):
            for si, sent in enumerate(split_sentences(para), 1):
                tags = detect_roles(sent)
                if not tags:
                    continue  # untagged sentences remain in source text; no unverified label is stored
                units.append({
                    "doc_id": doc_id, "doc_type": typ, "p": pi, "s": si,
                    "text": sent, "signals": tags,
                })
        role_doc_counts = collections.Counter(t for u in units for t in u["signals"])
        findings = []
        for name, (wanted_type, rx) in FORMULAS.items():
            if typ != wanted_type:
                continue
            unit_hits = [u["text"] for u in units if re.search(rx, u["text"])]
            hits = list(dict.fromkeys(unit_hits))
            # Dedupe and retain sentence-level evidence. In rare case a formula spans
            # a line break, fall back to direct text search.
            if not hits:
                hits = list(dict.fromkeys(sent for sent in split_sentences(body) if re.search(rx, sent)))
            if hits:
                findings.append({"pattern": name, "example_paras": hits[:2]})
                for hit in hits:
                    formula_hits[(name, typ)].append({"doc_id": doc_id, "url": doc["url"], "sentence": hit})
        closing = next((u["text"] for u in reversed(units) if "结语套语" in u["signals"]), "")
        # Write a readable plain text per document (verbatim cleaned body).
        (DOCS / f"{doc_id}.txt").write_text(body + ("\n" if not body.endswith("\n") else ""), encoding="utf-8")
        anno = {
            "doc_id": doc_id, "doc_type": typ, "title": doc["title"], "written_date": doc["written_date"],
            "url": doc["url"], "paragraph_count": len(paragraphs), "sentence_count": sum(len(split_sentences(x)) for x in paragraphs),
            "text_chars": doc["text_chars"], "role_signal_doc_counts": dict(role_doc_counts),
            "closing_phrase": closing, "formula_hits": findings,
            "annotation_method": "machine_first_pass_lexical_signals",
        }
        docs.append(anno)
        if units:
            units_out.append({"doc_id": doc_id, "doc_type": typ, "units": units})
        for w in FREQUENT_WORDS:
            n = body.count(w)
            if n:
                found_example = next((u["text"] for u in units if w in u["text"]), "")
                if not found_example:
                    found_example = next((s for s in split_sentences(body) if w in s), "")
                word_rows.append({"doc_id": doc_id, "doc_type": typ, "term": w, "occurrences": n,
                                  "example": found_example})


    assert len(docs) == 667
    with (ANN / "doc_functions.jsonl").open("w", encoding="utf-8") as f:
        for a in docs:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")
    with (ANN / "sentence_units.jsonl").open("w", encoding="utf-8") as f:
        for a in units_out:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")
    with (ANN / "term_observations.jsonl").open("w", encoding="utf-8") as f:
        for a in word_rows:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")
    coverage = {a["doc_id"]: a for a in docs}
    pattern_stats = {}
    for (name, typ), hits in formula_hits.items():
        dhits = {h["doc_id"]: h for h in hits}
        pattern_stats[name] = {
            "doc_type": typ, "document_count": len(dhits), "occurrences_in_sentences": len(hits),
            "doc_ids": sorted(dhits), "examples": list(dhits.values())[:4],
        }
    term_stats = {}
    by_term = collections.defaultdict(list)
    for r in word_rows:
        by_term[r["term"]].append(r)
    for term, rr in by_term.items():
        by_type = collections.Counter()
        for r in rr:
            by_type[r["doc_type"]] += 1
        strongest = max(rr, key=lambda r: (len(r["example"]), r["occurrences"]))
        term_stats[term] = {
            "document_count": len(rr), "occurrences_total": sum(r["occurrences"] for r in rr),
            "document_count_by_type": dict(by_type.most_common()),
            "example": {"doc_id": strongest["doc_id"], "doc_type": strongest["doc_type"], "text": strongest["example"]},
        }
    role_stats = {}
    for tag in list(ROLE_RX) + ["主送"]:
        dhits = {d["doc_id"]: d for d in docs if d["role_signal_doc_counts"].get(tag)}
        role_stats[tag] = {
            "documents": len(dhits),
            "by_type": dict(collections.Counter(d["doc_type"] for d in dhits.values()).most_common()),
        }
    doc_len_by_type = {}
    for typ in sorted({d["doc_type"] for d in rows}):
        lens = sorted(d["text_chars"] for d in rows if d["doc_type"] == typ)
        n = len(lens)
        docus = [a for a in docs if a["doc_type"] == typ]
        doc_len_by_type[typ] = {
            "documents": n, "text_chars_total": sum(lens), "median": statistics.median(lens),
            "p90": lens[int(0.9 * (n - 1))] if n else None, "min": min(lens), "max": max(lens),
            "documents_with_closing_phrase": sum(bool(a["closing_phrase"]) for a in docus),
        }
    PAT.write_text(json.dumps({
        "method": "确定性词面线索首轮标注；计数单位是文档数，统计仅描述这批公开材料，不是正确率或标准要求",
        "corpus_size": len(rows), "formula_patterns": pattern_stats, "terms": term_stats,
        "role_signals": role_stats, "text_length_by_type": doc_len_by_type,
        "documents_annotated": len(docs), "documents_with_units": len(units_out),
        "units_total": sum(len(x["units"]) for x in units_out),
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    # Manifest: no body, easy to filter in CSV/Excel.
    fields = ["doc_id", "corpus_layer", "doc_type", "title", "issuer", "written_date", "document_no",
              "source_portal", "url", "raw_file", "raw_sha256", "text_sha256", "text_chars"]
    with (ROOT / "index.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for d in rows:
            w.writerow(d)
    (ROOT / "manifest.json").write_text(
        json.dumps([{k: d.get(k) for k in fields + ["date_basis"]} for d in rows], ensure_ascii=False, indent=2),
        encoding="utf-8")
    print(json.dumps({
        "docs": len(docs), "annotated_docs": len(units_out), "units": sum(len(x["units"]) for x in units_out),
        "formula_patterns": len(pattern_stats), "terms": len(term_stats), "roles": len(role_stats),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
