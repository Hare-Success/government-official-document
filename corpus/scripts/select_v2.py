import sys,json,re,collections,hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (r/'beijing_2026.jsonl').open(encoding='utf-8')]
TYPES=['决议','决定','命令（令）','公告','通告','意见','通知','通报','报告','请示','批复','议案','函','纪要']
for d in rows:
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',d['title'])
    d['doc_type']=next((typ for typ in TYPES if t.endswith(typ)),None)
    d['ntitle']=re.sub(r'\s+','',d['title']); d['norm_fp']=hashlib.sha256(re.sub(r'\s+','',d['body']).encode()).hexdigest() if d['body_chars']>=100 else None
    d['endsign']=bool(re.search(r'(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\s*$',d['body'].strip()))
    d['closing']=bool(re.search(r'特此(?:通知|通告|公告|函复|函告|报告|批复)',d['body']))
valid=[d for d in rows if d['doc_type'] and d['written_date'].startswith('2026') and d['body_chars']>=100 and d['validity']=='是' and d['list_flag']=='是']
seen_fp=set(); seen_title_date=set(); dedup=[]
for d in valid:
    key=(d['ntitle'],d['written_date'])
    if d['norm_fp'] in seen_fp or key in seen_title_date:
        print('dedupe',d['id'],d['title'][:90],d['written_date'],'same_fp',d['norm_fp'] in seen_fp,'same_title_date',key in seen_title_date); continue
    seen_fp.add(d['norm_fp']); seen_title_date.add(key); dedup.append(d)
print('eligible after strict dedup',len(dedup))
def tier(d):
    if d['body_chars']>=300 or (d['body_chars']>=180 and d['endsign']): return 0
    if d['closing'] and d['body_chars']>=100: return 1
    return 2
dedup.sort(key=lambda d:(tier(d),-int(d['endsign']),-int(d['closing']),-d['body_chars'],d['id']))
sel=dedup[:600]
print('final types',collections.Counter(d['doc_type'] for d in sel),'tiers',collections.Counter(tier(d) for d in sel),'unique',len({d['norm_fp'] for d in sel}))
print('last 6:')
for d in sel[-6:]: print(tier(d),d['body_chars'],d['title'][:80],d['endsign'],d['closing'])
(r/'beijing_selected_v2.jsonl').write_text('\n'.join(json.dumps(d,ensure_ascii=False) for d in sel)+'\n',encoding='utf-8')
# also save removal / exclusion log
