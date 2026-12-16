import sys,json,re,hashlib,collections,subprocess
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
root=Path(r"D:\SkillProjects\government-official-document-skill\corpus")
rows=[json.loads(x) for x in (root/'beijing_2026.jsonl').open(encoding='utf-8')]
types='决议|决定|命令（令）|命令|公报|公告|通告|意见|通知|通报|报告|请示|批复|议案|函|纪要'
def typ(r):
    t=re.sub(r'[“”"《》〈〉（）() 　\xa0\u200b]','',r['title'])
    m=re.search('('+types+')$',t); return m.group(1).replace('命令（令）','命令') if m else None
def norm(r): return re.sub(r'\s+','',re.sub(r'（?此件(?:公开发布|依申请公开|主动公开|不予公开)）?','',r['body']))
def endsign(r): return bool(re.search(r'(?:19|20)\d{2}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日\s*$',r['body'].strip()))
for r in rows:
    r['doc_type']=typ(r); r['norm_fingerprint']=hashlib.sha256(norm(r).encode()).hexdigest() if r['body_chars']>=100 else None
eligible=[r for r in rows if r['doc_type'] and r['written_date'].startswith('2026') and r['body_chars']>=100]
seen=set(); uniq=[]
for r in eligible:
    if r['norm_fingerprint'] in seen: continue
    seen.add(r['norm_fingerprint']); uniq.append(r)
core=[r for r in uniq if (r['body_chars']>=180 and endsign(r)) or r['body_chars']>=300]
rest=[r for r in uniq if r not in core]
# Fill 600 using short docs which themselves have a visible closing/signature; no attachment-only or empty stubs.
score=lambda r: (len(re.findall(r'特此(?:通知|通告|公告|函复|函告)',r['body'])), '20' in r['body'],'联系' in r['body'],r['body_chars'])
rest_complete=[r for r in rest if r['body_chars']>=150 and (re.search(r'特此(?:通知|通告|公告|函复|函告)',r['body']) or endsign(r))]
for r in rest_complete:
    r['has_closing']=bool(re.search(r'特此(?:通知|通告|公告|函复|函告)',r['body']))
# choose highest substantive short-policy notices among those with formal closing+sig
rest_complete.sort(key=lambda r:(-r['has_closing'],-r['body_chars']))
sel=core+rest_complete[:600-len(core)]
print('core',len(core),'fill',len(sel)-len(core),'total',len(sel),'types',collections.Counter(r['doc_type'] for r in sel))
print('fill picks:')
for r in sel[len(core):]: print(r['body_chars'],r['doc_type'],r['title'][:80],r['url'])
# keep all core+fill as manifest, other samples kept raw only in beijing_2026.
assert len(sel)==600
assert len({r['norm_fingerprint'] for r in sel})==600
# final docs with readable original text under docs/ + provenance manifest
out=root/'selected_beijing600.jsonl'
with out.open('w',encoding='utf-8') as f:
    for r in sel: f.write(json.dumps(r,ensure_ascii=False)+'\n')
manifest=[]
for i,r in enumerate(sorted(sel,key=lambda r:(r['written_date'],r['id'])),1):
    manifest.append({'doc_id':f'DOC{i:03d}','source_id':r['id'],'type':r['doc_type'],'title':r['title'],'issuer':r['org'],'written_date':r['written_date'],'document_no':r['document_no'],'source_url':r['url'],'raw_file':r['raw_file'],'raw_sha256':r['raw_sha256'],'text_sha256':hashlib.sha256(r['body'].encode()).hexdigest(),'body_chars':r['body_chars']})
(root/'manifest_preliminary.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('selected',len(sel),'total body chars',sum(r['body_chars'] for r in sel),'range',min(r['written_date'] for r in sel),max(r['written_date'] for r in sel),'issuers',len({r['org'] for r in sel}))
print('date by year',collections.Counter(r['written_date'][:4] for r in sel))
