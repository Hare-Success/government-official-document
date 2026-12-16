import sys,json
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill')
# update final README quote; ensure files show 667 and card JSON includes final updated wording? The card JSON is earlier text, need regenerate md-> or just note md final. Sync the JSON from edited md? JSON has editorial earlier claims (7 vs9) now stale. Modify the one affected JSON card caution.
p=r/'corpus'/'analysis'/'style_cards.json'; j=json.loads(p.read_text(encoding='utf-8'))
for c in j['cards']:
    if c['card'].startswith('意见'): c['caution']='12篇中7篇为北京地区教育入学或招生类意见，其余涉及城市发展、农业农村、住房与零工市场，主题集中；其他篇也以北京地区为主。只可指导相近语境，不外推为所有意见的固定结构；文种边界仍按行文目的判断。'
    if c['card'].startswith('报告'):
        c['observations'][1]='报告正文可见“受…委托”交代报告受托身份，两份计划与预算报告写明提请审议；本库未见正文直接使用“现将…报告如下”。三篇均为大型年度或专题报告，不能把长篇幅和固定称谓视为所有报告的通用要求。'
p.write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf-8')
# Sync install for README only (not install corpus unless asked; merely project docs).
w=r/'README.md'; i=Path(r'C:\Users\Administrator\.agents\skills\government-official-document\README.md'); i.write_text(w.read_text(encoding='utf-8'),encoding='utf-8')
print('README copied', len(w.read_bytes()))
# final file existence / size summary
for rel in ['corpus/README.md','corpus/corpus_final.jsonl','corpus/index.csv','corpus/manifest.json','corpus/analysis/usage-cards.md','corpus/analysis/style_cards.json','corpus/analysis/patterns.json','corpus/analysis/coverage_counts.json','corpus/annotations/doc_functions.jsonl','corpus/annotations/sentence_units.jsonl','corpus/annotations/term_observations.jsonl']:
    p=r/rel; print(rel,p.stat().st_size)
print('docs',len(list((r/'corpus'/'docs').glob('*.txt'))),'raw html/json/pdf files',sum(p.is_file() for p in (r/'corpus'/'raw').rglob('*')))
