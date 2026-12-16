import sys,json,re,hashlib,collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'beijing_2026.jsonl').open(encoding='utf-8')]
TYPES=['决议','决定','命令（令）','公告','通告','意见','通知','通报','报告','请示','批复','议案','函','纪要'] # exclude 公报; statistical bulletin not statutory 公报
for d in rows:
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',d['title'])
    d['doc_type']=next((typ for typ in TYPES if t.endswith(typ)),None)
    d['norm_fp']=hashlib.sha256(re.sub(r'\s+','',d['body']).encode()).hexdigest() if d['body_chars']>=100 else None
    d['endsign']=bool(re.search(r'(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\s*$',d['body'].strip()))
    d['closing']=bool(re.search(r'特此(?:通知|通告|公告|函复|函告|报告|批复)',d['body']))
# eligibility: statutory type by title ending, in-year written date, full text >=100 chars, portal marks it valid and active listed flag
valid=[d for d in rows if d['doc_type'] and d['written_date'].startswith('2026') and d['body_chars']>=100 and d['validity']=='是' and d['list_flag']=='是']
seen=set(); uniq=[]
for d in valid:
    if d['norm_fp'] in seen: continue
    seen.add(d['norm_fp']); uniq.append(d)
print('eligible unique active docs',len(uniq),collections.Counter(d['doc_type'] for d in uniq))
print('with core (>=300 or >=180+sign) ',sum(d['body_chars']>=300 or (d['body_chars']>=180 and d['endsign']) for d in uniq))
# Ranking: prioritize full main text with ending signature, then explicit closing, then substantive text size. Do not pick attachment-only shells.
def tier(d):
    if d['body_chars']>=300 or (d['body_chars']>=180 and d['endsign']): return 0
    if d['closing'] and d['body_chars']>=100: return 1
    if d['endsign']: return 2
    return 3
uniq.sort(key=lambda d:(tier(d),-int(d['endsign']),-int(d['closing']),-d['body_chars'],d['id']))
sel=uniq[:600]
print('tiers',collections.Counter(tier(d) for d in sel),'last 15 titles')
for d in sel[-15:]: print(tier(d),d['body_chars'],d['closing'],d['endsign'],d['title'][:78])
print('types',collections.Counter(d['doc_type'] for d in sel),'missing',sorted(set(TYPES)-{d['doc_type'] for d in sel}))
print('chars total',sum(d['body_chars'] for d in sel),'minmax',min(d['body_chars'] for d in sel),max(d['body_chars'] for d in sel),'issuers',len({d['org'] for d in sel}))
print('validity',collections.Counter(d['validity'] for d in sel),'listflag',collections.Counter(d['list_flag'] for d in sel))
assert len(sel)==600 and len({d['norm_fp'] for d in sel})==600
(r/'beijing_selected_clean.jsonl').write_text('\n'.join(json.dumps(d,ensure_ascii=False) for d in sel)+'\n',encoding='utf-8')
