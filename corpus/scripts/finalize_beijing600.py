import sys,json,re,collections,hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
sel=[json.loads(x) for x in (r/'selected_beijing600.jsonl').open(encoding='utf-8')]
x=[x for x in sel if x['doc_type']=='公报']
print('stats bulletin titles',[(d['title'],d['id']) for d in x])
assert len(x)==1
keep=[d for d in sel if d['doc_type']!='公报']; assert len(keep)==599
rows=[json.loads(x) for x in (r/'beijing_2026.jsonl').open(encoding='utf-8')]
# Recompute the same content-based dedup fingerprint used for the selected main set.
for d in rows:
    if d['body_chars'] >= 100:
        nd = re.sub(r'\s+', '', re.sub(r'（?此件(?:公开发布|依申请公开|主动公开|不予公开)）?', '', d['body']))
        d['norm_fingerprint'] = hashlib.sha256(nd.encode()).hexdigest()
def typ(d):
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',d['title']); m=re.search(r'(决议|决定|命令（令）|命令|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要)$',t); return m.group(1) if m else None
def endsign(d): return bool(re.search(r'(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\s*$',d['body'].strip()))
used={d['norm_fingerprint'] for d in keep}
extra=[]
for d in rows:
    if not (typ(d) and d['written_date'].startswith('2026') and d['body_chars']>=100 and d['norm_fingerprint'] not in used): continue
    if re.search(r'规划|指导意见|实施意见|方案|指南|提要|通知$', d['title']) is None: continue
    if not (d['body_chars']>=100): continue
    # supplement only meaningful notice text with visible closing/signoff, not attachments-only
    if not ('特此通知' in d['body'] or endsign(d)): continue
    extra.append(d)
# prefer documents with a full main text including closing and some action/request language
extra.sort(key=lambda d: -(len(re.findall(r'(?:特此通知|请|现将|现予)',d['body'])) + (d['body_chars']>=180)*3))
d=extra[0]; print('replacement',d['id'],typ(d),d['body_chars'],d['title'],d['body'][-120:].replace('\n',' / '))
d['doc_type']=typ(d); keep.append(d); assert len(keep)==600 and len({z['id'] for z in keep})==600 and len({z['norm_fingerprint'] for z in keep})==600
sel=sorted(keep,key=lambda z:(z['written_date'],z['id']))
(r/'selected_final.jsonl').write_text('\n'.join(json.dumps(z,ensure_ascii=False) for z in sel)+'\n',encoding='utf-8')
print('final',len(sel),collections.Counter(z['doc_type'] for z in sel))
print('date range',min(z['written_date'] for z in sel),max(z['written_date'] for z in sel))
