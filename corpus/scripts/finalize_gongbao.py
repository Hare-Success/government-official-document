import sys,json,re,hashlib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
r=Path(r'D:\SkillProjects\government-official-document-skill\corpus')
g=json.loads((r/'gongbao_selected.json').read_text(encoding='utf-8'))
for x in g:
    lines=x['text'].splitlines(); filtered=[l for l in lines if not (re.search(r'新华社记者 [^ ]+ 摄$',l) or re.search(r'新华社记者\s*[^ ]+\s*摄$',l))]
    print('gazette paragraphs',len(lines),'->',len(filtered),'removed',len(lines)-len(filtered))
    x['text']='\n'.join(filtered); x['text_chars']=len(re.sub(r'\s','',x['text'])); x['caveats']+=' 网页原文夹排的6条图片说明（含“新华社记者…摄”）已剔除，只保留公报文字，不改正文。'
    x['raw_text_sha256']=x.get('raw_sha256'); x['raw_sha256']=hashlib.sha256((r/x['raw_file']).read_bytes()).hexdigest(); x['text_sha256']=hashlib.sha256(x['text'].encode()).hexdigest()
(r/'gongbao_selected.json').write_text(json.dumps(g,ensure_ascii=False,indent=2),encoding='utf-8')
# regenerate final corpus by appending to assembled old file (avoid rerunning subprocessor code)
p=r/'corpus_final.jsonl'; rows=[json.loads(l) for l in p.open(encoding='utf-8')]; rows=[x for x in rows if x['doc_type']!='公报'];
for d in g:
    rows.append({'doc_id':'','id':'','corpus_layer':'scarcity_supplement','source_portal':'中国政府网—受权发布（公报原文）','doc_type':'公报','title':d['title'],'issuer':d['issuer'],'written_date':d['date'],'date_basis':d['date_basis'],'url':d['url'],'raw_file':d['raw_file'],'raw_sha256':d['raw_sha256'],'text_sha256':d['text_sha256'],'text_chars':d['text_chars'],'completeness_note':d['caveats'],'source_channel':d['source_channel'],'body':d['text']})
for i,x in enumerate(rows,1): x['doc_id']=f'DOC{i:04d}'; x['id']=x['doc_id']
print('rows',len(rows),'types',sorted(set(x['doc_type'] for x in rows)),'missing',[t for t in ['决议','决定','命令（令）','公报','公告','通告','意见','通知','通报','报告','请示','批复','议案','函','纪要'] if not any(x['doc_type']==t for x in rows)])
assert len(rows)==650 and len({x['url'] for x in rows})==650 and len({re.sub(r'\s','',x['body']) for x in rows})==650
p.write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rows)+'\n',encoding='utf-8'); print('wrote',p)
