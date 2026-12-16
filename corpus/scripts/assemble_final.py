import sys,json,re,hashlib,collections
from pathlib import Path
from lxml import html
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus'); res=r/'research'
def sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def norm(s): return re.sub(r'\s+','',s)
main=[json.loads(x) for x in (r/'corpus.jsonl').open(encoding='utf-8')]
base=[x for x in main if x['corpus_layer']=='main600']; assert len(base)==600
supp=[x for x in main if x['corpus_layer']!='main600']; assert len(supp)==28
# Buyuan + increments limited to eligible public official documents in content; exclude 2025 backups, disputed draft only.
req=json.loads((res/'request-minutes.json').read_text(encoding='utf-8'))
cb=json.loads((res/'circular-bill.json').read_text(encoding='utf-8'))
new=[]; rejected=[]
for d in req['documents']:
    typ=d['type']; assert typ in ('请示','纪要') and d['year']==2026
    body=clean=d['text']; body=re.sub(r'\r\n?','\n',body).strip()
    # Remove only a redundant title line that a subagent inserted at top for docs lacking it? Keep as supplied, flagged separately.
    new.append({'doc_id':'','source_record_id':d.get('id'),'corpus_layer':'scarcity_supplement','source_portal':'地方政府门户—政务公开（专项查证）','doc_type':typ,'title':d['title'],'issuer':d.get('issuer',''),'written_date':d['date'],'date_basis':d.get('date_type',''),'document_no':d.get('document_no',''),'url':d['url'],'raw_file':'research/'+d['raw_file'],'raw_sha256':hashlib.sha256((r/'research'/d['raw_file']).read_bytes()).hexdigest(),'text_sha256':sha(body),'text_chars':len(re.sub(r'\s','',body)),'completeness_note':d.get('caveats',''),'source_channel':d.get('source_channel',''),'body':body})
for d in cb:
    if str(d.get('selection_status','')).startswith('backup_needs_review'): rejected.append(d); continue
    body=re.sub(r'\r\n?','\n',d['text']).strip()
    new.append({'doc_id':'','source_record_id':d.get('id'),'corpus_layer':'scarcity_supplement','source_portal':'部门/地方人民政府官网（专项查证）','doc_type':d['type'],'title':d['title'],'issuer':d.get('issuer',''),'written_date':d['date'].split('（')[0],'date_basis':d.get('evidence',''),'document_no':d.get('document_no',''),'url':d['url'],'raw_file':'research/'+d['raw_file'],'raw_sha256':hashlib.sha256((r/'research'/d['raw_file']).read_bytes()).hexdigest(),'text_sha256':sha(body),'text_chars':len(re.sub(r'\s','',body)),'completeness_note':d.get('caveats',''),'source_channel':d.get('source_channel',''),'body':body})
# Keep only clearly verified 2026 docs: circular-bill list includes 7 valid; unresolved 8th skipped; request-minutes documents 14 all 2026.
print('req n',len(req['documents']),'cb record',len(cb),'new',len(new),'reject',len(rejected))
allrows=base+supp+new
for i,x in enumerate(allrows,1):
    x['doc_id']=f'DOC{i:04d}'; x['id']=x['doc_id']
# assign sequential text sha after optional title prefix; keep original hashes.
counts=collections.Counter(x['doc_type'] for x in allrows); print('total',len(allrows),'types',counts)
print('by layer',collections.Counter(x['corpus_layer'] for x in allrows),'total chars',sum(x['text_chars'] for x in allrows))
print('missing types',[t for t in ['决议','决定','命令（令）','公报','公告','通告','意见','通知','通报','报告','请示','批复','议案','函','纪要'] if counts[t]==0])
print('dups text?',len(allrows)-len({norm(x['body']) for x in allrows}),'dups urls',len(allrows)-len({x['url'] for x in allrows}))
assert len(allrows)==649 and len({norm(x['body']) for x in allrows})==649
# write corpus; remove internal combined body for lighter index? keep all fields as corpus. Fine.
with (r/'corpus_final.jsonl').open('w',encoding='utf-8') as f:
    for x in allrows: f.write(json.dumps(x,ensure_ascii=False)+'\n')
print('final written')
