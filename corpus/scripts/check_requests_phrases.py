import sys,json,re,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(r'D:\SkillProjects\government-official-document-skill\corpus\corpus_final.jsonl',encoding='utf-8')]
# find variants and counts among all documents, all data justified by actual text
for q in ['请遵照执行','请认真贯彻执行','请结合实际认真贯彻落实','请认真贯彻落实','请结合实际抓好落实','请结合实际','妥否','请批示','请予','申请拨付','请审批','特此请示','请示如下','现呈报','希望','希望你们','提出意见','请认真组织','请按']:
    a=[x for x in rows if q in x['body']];print(q,len(a),collections.Counter(x['doc_type'] for x in a).most_common(3))
print('\nSENTENCE examples of 请... from 通知')
k=0
for x in rows:
    if x['doc_type']=='通知' and k<20:
        for m in re.finditer(r'[^。\n]{0,35}请结合实际[^。\n]{0,40}[。]',x['body']):
            print(x['doc_id'],m.group(0)[:100]); k+=1
        if k>=20: break
print('\nExamples 特此请示/请批示/请予批准:')
for q in ['特此请示','请批示','当否','请予批准','请予审核','请予以拨付','请审批拨付','请予审议','请审议','请予批准','请予安排','特此报告','专此报告','请函复']:
    ds=[(x['doc_id'],x['doc_type'],x['body']) for x in rows if q in x['body']]; 
    if ds:
        x=ds[0]; mm=re.search(r'[^\n。！？]*'+re.escape(q)+r'[^\n。！？]*[。！？]?',x[2]); print(q,[(d[0],d[1]) for d in ds[:10]],'ex:', mm.group(0)[-105:] if mm else '')
