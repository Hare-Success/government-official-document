import sys,json,re,collections,statistics,hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
rows=[json.loads(l) for l in (r/'corpus_final.jsonl').open(encoding='utf-8')]
# verify first 8 Beijing - according to main; type etc.
tally=collections.Counter(x['doc_type'] for x in rows); print(len(rows),'docs total',sum(x['text_chars'] for x in rows),'total chars')
print(tally)
# per source stats
for portal in sorted({x['source_portal'] for x in rows}): print(portal,sum(x['source_portal']==portal for x in rows))
# shares of 15 types etc
bytype={}
for t in ['通知','通告','公告','意见','决定','决议','命令（令）','报告','批复','函','公报','请示','通报','议案','纪要']:
    a=[x for x in rows if x['doc_type']==t]; ll=sorted(x['text_chars'] for x in a); bytype[t]={'documents':len(a),'chars':sum(ll),'min':min(ll),'median':statistics.median(ll),'max':max(ll),'bulked_median_of_text_chars':statistics.median([x['text_chars'] for x in a])}
# write final counts json
(r/'analysis'/'coverage_counts.json').write_text(json.dumps({'total_documents':len(rows),'total_characters_no_whitespace':sum(x['text_chars'] for x in rows),'by_type':bytype,'by_layer':dict(collections.Counter(x['corpus_layer'] for x in rows)),'by_source':dict(collections.Counter(x['source_portal'] for x in rows)),'written_years':dict(collections.Counter(x['written_date'][:4] for x in rows)),'documents_with_raw':sum((r/x['raw_file']).exists() for x in rows),'unique_urls':len({x['url'] for x in rows}),'unique_normalized_bodies':len({re.sub(r'\s','',x['body']) for x in rows})},ensure_ascii=False,indent=2),encoding='utf-8')
# README for corpus
readme='''# 公文语言语料库（2026 公开样本）

本目录是实证语料与句式观察，不是公文审查的硬规则正文。审查时可按文种、用途按需引用；不得用出现频次直接判“错误”，也不得把少数样本的写法当唯一规范。

## 数量与边界\n\n- 主集 **600 篇**：北京市政府官网「政策文件」2026 年成文、列表中有效/推荐的公开文件，逐页提取正文。600 篇均为独立 URL、正文指纹去重，经过补样到 600。\n- 补充 **67 篇**：中国人大网 2026 年决议/决定/公告 20 篇（含公告6）、国务院公报发布的完整国务院令 25 篇、2026 年二十届五中全会公报 1 篇、生态环境部/省市政府官网通报4篇、请示8篇、纪要6篇、议案3篇。以补充稀缺文种为主。\n- 合计 **667 篇**：15 种法定文种都有；覆盖并不均衡，通知531篇，函/批复/公报各仅1篇，报告3篇等。稀缺文种词表只能作为低强度观察。\n- 年份口径：主集按页面[成文日期]且成于2026年；25篇国务院令按令文签署日期均在2026年（公告页发布也在2026年）；少数稀缺件日期按成文、通过或发布日期，具体记录在每条 `written_date`、`date_basis`。\n- 未把2025备选、征求意见稿、模板、新闻稿、纯图片/无正文页、只有规章正文的“部委令”页、统计公报、行政规范性文件目录纳入正库。发布稿正文不等于原红头件扫描；附件未展示的，语料只含官网正文，不能宣告附件已审。\n\n## 文件结构\n\n- `corpus_final.jsonl`：唯一主数据，每行一篇原始字段（doc_id, doc_type, title, issuer, written_date, date_basis, document_no, source_portal, url, raw_file, raw_sha256, text_sha256, text_chars, body, 以及其他采集字段）。\n- `docs/DOCxxxx.txt`：逐篇正文纯文本（正文抽取、字体/版式信息不在内）。`raw/`：官方 HTML、公报页面等原始响应，供重新提取核对。`index.csv`/`manifest.json`：轻量索引。\n- `annotations/`：`doc_functions.jsonl`（逐篇段落数/句数/功能信号命中/结语和句式观察）、`sentence_units.jsonl`（带段落句序号的功能标签摘录）、`term_observations.jsonl`（候选书面词的出现次数和例句）。标记方法是词面信号首轮，不是专家逐句人工校对。\n- `analysis/patterns.json`：31 个候选句式的文档数和例句、15 个功能标签分布、35 个候选书面词统计、各文种正文长度。`analysis/usage-cards.md`/`style_cards.json`：15 张文种用法卡（通知、通告、公告、请示、报告、批复、函、通报、议案、决议、命令（令）、公报、纪要、意见、决定）；只作上下文匹配时参考。\n- `research/`：稀缺文种调研、公开发源线索及排除说明；不是主语料的统计输入。\n\n## 怎么用\n\n1. 先确认用户文种（不能仅看标题，按现有审查规则）。\n2. 判断问题涉及官方硬规范、文本客观错误，还是用词/句式/语体可选改善。\n3. 只有需要比较词句是否得体、常见的表达时才查 `analysis/usage-cards.md`，按文种和用途取 1–3 个实际例子；核对语境、主送对象、事实和程度，不机械套话。\n4. 同义/可选表达都适合时并列或保留原文；用户单位规范、特定政策提法优先通过材料确认。\n5. 引用时区分“依据规则/标准”（明确错误）与“本库中若干次见到的写法”（至多优化建议或只用作用户选择）。不能以“某范文这样写”为由判其他写法错误。\n\n## 统计解释与复现\n\n`text_chars` 是去除空白后的字符数，含引用的附件/规章正文（如果官网正文页实为合并稿，来源范围逐篇注明）。`analysis/patterns.json` 统计句子类别时采用词面正则，可能包含误命中；`usage-cards.md` 是人工筛出的卡，只保留经全量计算复核的观察。`sentence_units.jsonl` 的 `signals` 不是“唯一正确分类”。计数文档数不是独立机关数，不是规范性频次，更不能推断全国正式公文总体分布。\n\n`coverage_counts.json` 为总量口径；`manifest.json` 逐篇可回链原文。采集时 2026 年已公开页面为时间快照（2026-12-16/17）；有的页面的URL日期、发布日、成文日、会议通过日不同，均按字段注明。\n\n`scripts/` 保留采集、抽取、标注、统计脚本。`build_style_cards.py` 是首轮草稿脚本；最终用法卡及措辞后审以 `usage-cards.md`/`style_cards.json` 为准。\n'''
(r/'README.md').write_text(readme,encoding='utf-8')
print('wrote README + coverage')
