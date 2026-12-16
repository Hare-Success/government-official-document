import sys,json,re,collections,hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
rows=[json.loads(l) for l in (r/'corpus_final.jsonl').open(encoding='utf-8')]
sc=json.loads((r/'sc_orders_all.json').read_text(encoding='utf-8'))
# Replace prior 8 partial SC/ministry pages (GZ001-8, URL under gov.cn/gongbao) with current 2026-signed full SCR orders.
newbase=[x for x in rows if not (x['doc_id'].startswith('DOC06') and x['doc_type']=='命令（令）')]
print('original',len(rows),'without incomplete orders',len(newbase))
for x in sc:
    if not x['signed_date'].startswith('2026'): continue
    newbase.append({'corpus_layer':'scarcity_supplement','source_portal':'中国政府网—国务院公报','doc_type':'命令（令）','title':x['title'],'issuer':'国务院','written_date':x['signed_date'],'date_basis':'正文令首签署日期；与公报网页发布日期分开','document_no':x['number'],'issue_title':x['issue_title'],'url':x['url'],'raw_file':x['raw_file'],'raw_sha256':x['raw_sha256'],'text_sha256':hashlib.sha256(x['body'].encode()).hexdigest(),'text_chars':x['body_chars'],'body':x['body']})
print('new total',len(newbase),collections.Counter(x['doc_type'] for x in newbase))
assert len(newbase)==667
for i,x in enumerate(newbase,1): x['doc_id']=f'DOC{i:04d}'; x['id']=x['doc_id']
assert len({x['url'] for x in newbase})==len(newbase) and len({re.sub(r'\s','',x['body']) for x in newbase})==len(newbase)
(r/'corpus_final.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in newbase)+'\n',encoding='utf-8')
# normalize source statuses to 700? record excluded orders as audit trail
(r/'analysis'/'excluded_supplementals.json').write_text(json.dumps({'reason':'部委令页面仅刊规章正文和括注公布说明，无完整令头/签署/现予公布；不计入命令（令）证据','excluded':'gazette_orders_selected.json 8条原始页(含1条国务院令与7条部委令)；该国务院令852号已由完整原件替代计入','orders_full_2026':25,'orders_signed_2025':5},ensure_ascii=False,indent=2),encoding='utf-8'); print('done')

